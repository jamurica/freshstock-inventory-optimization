param(
    [string] $Chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe',
    [string[]] $Name
)

$ErrorActionPreference = 'Stop'
$exports = Join-Path $PSScriptRoot 'exports'
$scratch = Join-Path ([IO.Path]::GetTempPath()) ('freshstock-vector-' + [Guid]::NewGuid())
$null = New-Item -ItemType Directory $scratch
$culture = [Globalization.CultureInfo]::InvariantCulture
$pxPerMm = 96 / 25.4
$padMm = 1.5
$combinedPreviews = 'p3_as_is', 'p3_to_be', 'p4_to_be'

function Format-Number([double] $value) { $value.ToString('0.###', $culture) }

$template = @'
<!doctype html>
<meta charset="utf-8">
<title>FreshStock | EXPORT_NAME</title>
<style>
@page { size: PAGE_WIDTHmm PAGE_HEIGHTmm; margin: 0; }
html, body { margin: 0; background: white; }
.plate { position: absolute; top: PADmm; left: PADmm; width: ART_WIDTHmm; height: ART_HEIGHTmm; }
.plate > svg { display: block; width: 100% !important; height: 100% !important; }
</style>
<div class="plate">SVG_MARKUP</div>
'@

$items = Get-ChildItem -LiteralPath $exports -Filter '*.svg' | Where-Object {
    $_.BaseName -notin $combinedPreviews -and (!$Name -or $_.BaseName -in $Name)
}
foreach ($file in $items) {
    $markup = Get-Content -LiteralPath $file.FullName -Encoding utf8 -Raw
    $art = $markup.Substring($markup.IndexOf('<svg'))
    [xml] $svg = $art
    $dimensions = $svg.DocumentElement.GetAttribute('viewBox') -split '[\s,]+'
    $width = [double]::Parse($dimensions[2], $culture)
    $height = [double]::Parse($dimensions[3], $culture)
    $fontSizes = foreach ($element in $svg.SelectNodes("//*[local-name()='text']")) {
        $size = $element.GetAttribute('font-size')
        if ($size) {
            [double]::Parse($size.TrimEnd('p','x'), $culture)
        } elseif ($element.GetAttribute('style') -match 'font-size:\s*([0-9.]+)px') {
            [double]::Parse($Matches[1], $culture)
        }
    }
    if (!$fontSizes) { throw "No text sizes found in $($file.Name)" }
    $smallest = ($fontSizes | Measure-Object -Minimum).Minimum
    $portrait = [Math]::Min((170-2*$padMm)*$pxPerMm/$width, (243-2*$padMm)*$pxPerMm/$height)
    $landscape = [Math]::Min((255-2*$padMm)*$pxPerMm/$width, (169-2*$padMm)*$pxPerMm/$height)
    $scale = [Math]::Min([Math]::Max($portrait, $landscape), 10.5 / (0.75*$smallest))
    $orientation = if ($scale -le $portrait) { 'portrait' } else { 'landscape' }
    $minPt = 0.75 * $smallest * $scale
    if ($minPt -lt 8.0) { throw "A4 labels below 8 pt in $($file.Name): $minPt" }

    $artWidth = $width * $scale / $pxPerMm
    $artHeight = $height * $scale / $pxPerMm
    $pageWidth = $artWidth + 2*$padMm
    $pageHeight = $artHeight + 2*$padMm
    $html = $template.Replace('EXPORT_NAME', $file.BaseName).
        Replace('PAGE_WIDTH', (Format-Number $pageWidth)).Replace('PAGE_HEIGHT', (Format-Number $pageHeight)).
        Replace('ART_WIDTH', (Format-Number $artWidth)).Replace('ART_HEIGHT', (Format-Number $artHeight)).
        Replace('PAD', (Format-Number $padMm)).Replace('SVG_MARKUP', $art)

    $page = Join-Path $scratch ($file.BaseName + '.html')
    $pdf = Join-Path $scratch ($file.BaseName + '.pdf')
    $log = Join-Path $scratch ($file.BaseName + '.log')
    [IO.File]::WriteAllText($page, $html, [Text.UTF8Encoding]::new($false))
    $arguments = @(
        '--headless', '--disable-gpu', '--disable-background-networking',
        '--disable-crash-reporter', '--no-first-run', '--no-pdf-header-footer',
        ('--user-data-dir="' + (Join-Path $scratch 'profile') + '"'),
        ('--print-to-pdf="' + $pdf + '"'), ('"' + ([uri] $page).AbsoluteUri + '"')
    )
    $process = Start-Process -FilePath $Chrome -ArgumentList $arguments -WindowStyle Hidden -Wait -PassThru -RedirectStandardError $log
    if ($process.ExitCode -ne 0 -or !(Test-Path -LiteralPath $pdf)) {
        throw "PDF export failed for $($file.Name). See $log"
    }
    Copy-Item -LiteralPath $pdf -Destination $exports
    Write-Output ("{0}  {1}  {2}x{3} mm  min {4} pt" -f $file.BaseName, $orientation,
        (Format-Number $pageWidth), (Format-Number $pageHeight), (Format-Number $minPt))
}
