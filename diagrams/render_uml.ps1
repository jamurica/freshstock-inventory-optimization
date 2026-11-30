param(
    [Parameter(Mandatory = $true)]
    [string] $PlantUmlJar,
    [string] $Java = 'java'
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

$source = Join-Path $PSScriptRoot 'source'
$exports = Join-Path $PSScriptRoot 'exports'
$scratch = Join-Path ([IO.Path]::GetTempPath()) ('freshstock-uml-' + [Guid]::NewGuid())
$null = New-Item -ItemType Directory $scratch

& $Java -jar $PlantUmlJar -charset UTF-8 -checkonly $source
if ($LASTEXITCODE -ne 0) { throw 'PlantUML syntax check failed.' }

foreach ($format in 'svg', 'png') {
    & $Java -jar $PlantUmlJar -charset UTF-8 "-t$format" -o $scratch $source
    if ($LASTEXITCODE -ne 0) { throw "PlantUML $format export failed." }
}

$panelSets = @{
    p3_as_is = @('receipt', 'issue')
    p3_to_be = @('receipt', 'issue')
    p4_to_be = @('withdrawal', 'risk')
}
foreach ($file in Get-ChildItem $scratch -File) {
    $name = $file.Name
    if ($panelSets.ContainsKey($file.BaseName)) {
        $name = $file.BaseName + '_' + $panelSets[$file.BaseName][0] + $file.Extension
    }
    Copy-Item -LiteralPath $file.FullName -Destination (Join-Path $exports $name)
}

# Keep combined previews for existing links. Report-ready panels also stand alone.
$svgNs = 'http://www.w3.org/2000/svg'
$gap = 24
foreach ($variant in $panelSets.Keys) {
    $panels = @($variant, ($variant + '_' + $panelSets[$variant][1]))
    $pngs = @($panels | ForEach-Object {
        [Drawing.Image]::FromFile((Join-Path $scratch "$_.png"))
    })
    $width = [Math]::Max($pngs[0].Width, $pngs[1].Width)
    $height = $pngs[0].Height + $gap + $pngs[1].Height
    $sheet = [Drawing.Bitmap]::new($width, $height)
    $graphics = [Drawing.Graphics]::FromImage($sheet)

    $document = [Xml.XmlDocument]::new()
    $root = $document.CreateElement('svg', $svgNs)
    $root.SetAttribute('width', $width)
    $root.SetAttribute('height', $height)
    $root.SetAttribute('viewBox', "0 0 $width $height")
    $null = $document.AppendChild($root)
    $background = $document.CreateElement('rect', $svgNs)
    $background.SetAttribute('width', '100%')
    $background.SetAttribute('height', '100%')
    $background.SetAttribute('fill', 'white')
    $null = $root.AppendChild($background)

    try {
        $graphics.Clear([Drawing.Color]::White)
        $y = 0
        for ($i = 0; $i -lt $panels.Count; $i++) {
            $panel = $pngs[$i]
            $x = [int](($width - $panel.Width) / 2)
            $graphics.DrawImageUnscaled($panel, $x, $y)

            $activity = [Xml.XmlDocument]::new()
            $activity.Load((Join-Path $scratch ($panels[$i] + '.svg')))
            $nested = $document.ImportNode($activity.DocumentElement, $true)
            $nested.SetAttribute('x', $x)
            $nested.SetAttribute('y', $y)
            $null = $root.AppendChild($nested)
            $y += $panel.Height + $gap
        }

        $sheet.Save((Join-Path $exports "$variant.png"), [Drawing.Imaging.ImageFormat]::Png)
        $document.Save((Join-Path $exports "$variant.svg"))
    }
    finally {
        $graphics.Dispose()
        $sheet.Dispose()
        foreach ($panel in $pngs) { $panel.Dispose() }
    }
}

Get-ChildItem $scratch -File | Remove-Item
Remove-Item -LiteralPath $scratch
