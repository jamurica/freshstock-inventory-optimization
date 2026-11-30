param(
    [Parameter(Mandatory = $true)]
    [string] $ViewerJs,
    [Parameter(Mandatory = $true)]
    [string] $ViewerCss,
    [string] $Chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
)

$ErrorActionPreference = 'Stop'
$source = Join-Path $PSScriptRoot 'source'
$exports = Join-Path $PSScriptRoot 'exports'
$scratch = Join-Path ([IO.Path]::GetTempPath()) ('freshstock-bpmn-' + [Guid]::NewGuid())
$null = New-Item -ItemType Directory $scratch
Copy-Item -LiteralPath $ViewerJs -Destination (Join-Path $scratch 'viewer.js')
Copy-Item -LiteralPath $ViewerCss -Destination (Join-Path $scratch 'viewer.css')

$inputs = [ordered]@{}
foreach ($file in Get-ChildItem -LiteralPath $source -Filter '*.bpmn') {
    $inputs[$file.BaseName] = [Convert]::ToBase64String([IO.File]::ReadAllBytes($file.FullName))
}

$template = @'
<!doctype html>
<meta charset="utf-8">
<link rel="stylesheet" href="viewer.css">
<div id="canvas" style="width:1200px;height:800px"></div>
<pre id="result"></pre>
<script src="viewer.js"></script>
<script>
(async () => {
  const output = document.querySelector('#result');
  const decode = value => new TextDecoder().decode(Uint8Array.from(atob(value), char => char.charCodeAt(0)));
  const encode = value => btoa(Array.from(new TextEncoder().encode(value), byte => String.fromCharCode(byte)).join(''));
  const models = BPMN_MODELS;
  const padSvg = markup => {
    const root = new DOMParser().parseFromString(markup, 'image/svg+xml').documentElement;
    const [x, y, width, height] = root.getAttribute('viewBox').split(/\s+/).map(Number);
    const pad = 4;
    root.setAttribute('viewBox', [x - pad, y - pad, width + 2 * pad, height + 2 * pad].join(' '));
    root.setAttribute('width', width + 2 * pad);
    root.setAttribute('height', height + 2 * pad);
    return new XMLSerializer().serializeToString(root);
  };
  try {
    const viewer = new BpmnJS({ container: '#canvas', textRenderer: { externalStyle: { fontSize: 12 } } });
    const exports = {};
    for (const [name, content] of Object.entries(models)) {
      const { warnings } = await viewer.importXML(decode(content));
      if (warnings.length) throw new Error(name + ': ' + warnings.map(item => item.message).join(', '));
      const svg = padSvg((await viewer.saveSVG()).svg);
      const picture = new Image();
      picture.src = 'data:image/svg+xml;base64,' + encode(svg);
      await picture.decode();
      const raster = document.createElement('canvas');
      raster.width = 2 * (picture.width + 16);
      raster.height = 2 * (picture.height + 16);
      const context = raster.getContext('2d');
      context.fillStyle = 'white';
      context.fillRect(0, 0, raster.width, raster.height);
      context.drawImage(picture, 16, 16, picture.width * 2, picture.height * 2);
      exports[name] = { svg: encode(svg), png: raster.toDataURL('image/png').split(',')[1] };
    }
    output.textContent = encode(JSON.stringify(exports));
  } catch (error) {
    output.textContent = encode(JSON.stringify({ error: String(error.stack || error) }));
  }
})();
</script>
'@

$page = Join-Path $scratch 'export.html'
$domPath = Join-Path $scratch 'dom.txt'
$logPath = Join-Path $scratch 'chrome.log'
[IO.File]::WriteAllText($page, $template.Replace('BPMN_MODELS', ($inputs | ConvertTo-Json -Compress)))

$arguments = @(
    '--headless', '--disable-gpu', '--disable-background-networking',
    '--disable-crash-reporter', '--no-first-run', '--dump-dom', '--virtual-time-budget=40000',
    ('--user-data-dir="' + (Join-Path $scratch 'profile') + '"'),
    ('"' + ([uri] $page).AbsoluteUri + '"')
)
$process = Start-Process -FilePath $Chrome -ArgumentList $arguments -WindowStyle Hidden -Wait -PassThru -RedirectStandardOutput $domPath -RedirectStandardError $logPath
$result = [regex]::Match([string] (Get-Content -LiteralPath $domPath -Raw), '<pre id="result">([A-Za-z0-9+/=]+)</pre>')
if ($process.ExitCode -ne 0 -or -not $result.Success) {
    throw "Chrome export failed. See $logPath"
}

$content = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($result.Groups[1].Value))
$records = $content | ConvertFrom-Json
if ($records.error) { throw $records.error }

foreach ($name in $inputs.Keys) {
    $record = $records.$name
    $output = Join-Path $exports ($name + '_bpmn')
    [IO.File]::WriteAllBytes("$output.svg", [Convert]::FromBase64String($record.svg))
    [IO.File]::WriteAllBytes("$output.png", [Convert]::FromBase64String($record.png))
    Write-Output "$name : bpmn-js import and export OK (0 warnings)"
}
