# Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 · https://creativecommons.org/licenses/by-nc-nd/4.0/
[CmdletBinding()]
param(
    [string]$Dest = "C:\github\qualiaDB\docs\playground\anatomy-studio",
    [string]$QualiaRepo = "C:\github\qualiaDB",
    [string]$PortalRuntime
)
$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$target = [IO.Path]::GetFullPath($Dest)
if ($target.TrimEnd('\') -eq $root -or $target.StartsWith($root + '\', [StringComparison]::OrdinalIgnoreCase)) {
    throw "The import destination must be outside the source repository."
}

function Get-AtlasSha256([string]$Path) {
    $stream = [IO.File]::OpenRead([IO.Path]::GetFullPath($Path))
    $sha = [Security.Cryptography.SHA256]::Create()
    try { return [BitConverter]::ToString($sha.ComputeHash($stream)).Replace('-', '').ToLowerInvariant() }
    finally { $sha.Dispose(); $stream.Dispose() }
}

function Copy-Tree([string]$Source, [string]$Destination, [string[]]$ExtraOptions = @()) {
    # Robocopy supports the long canonical anatomical names on Windows.
    & robocopy $Source $Destination /E /XJ /R:1 /W:1 /NFL /NDL /NJH /NJS /NP @ExtraOptions | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "Copy failed ($LASTEXITCODE) from $Source to $Destination" }
}

$dist = Join-Path $root 'distribution'
$inventory = Join-Path $dist 'medical-atlas\distribution-active-release.json'
if (-not (Test-Path -LiteralPath $inventory -PathType Leaf)) { throw "Missing Medical Atlas distribution inventory" }
$queue = Join-Path $dist 'medical-atlas\queue.q42'
if ((Get-AtlasSha256 $queue) -ne 'decb8a1d5bf18cc571260cb8b46da7bdf63daf5c322b6d686953bb1fa18d1cdb') {
    throw "Medical Atlas queue digest mismatch"
}
[IO.Directory]::CreateDirectory($target) | Out-Null
Copy-Tree $dist (Join-Path $target 'distribution') @('/XD', (Join-Path $dist 'members\atlas-master'), '/XF','anatomy-atlas.hmc','*.poet-source.lock')
Copy-Tree (Join-Path $root 'web') (Join-Path $target 'web') @('/XD', 'qualia-runtime', '__pycache__')
Copy-Tree (Join-Path $root 'web') $target @('/XD', 'qualia-runtime', '__pycache__')
foreach ($tree in @('knowledge','research','production')) {
    Copy-Tree (Join-Path $root "master\$tree") (Join-Path $target "master\$tree") @('/XD','__pycache__','/XF','*.pyc')
}
Copy-Tree (Join-Path $root 'devdocs') (Join-Path $target 'devdocs')
Copy-Item -LiteralPath (Join-Path $root 'qapp.json') -Destination $target -Force
# Build the section-aware native reader once, or reuse an already built Medical Atlas runtime.
$runtime = Join-Path $target 'qualia-runtime'
if ($PortalRuntime) {
    $record = Get-Content -Raw -LiteralPath (Join-Path $PortalRuntime 'runtime.json') | ConvertFrom-Json
    if ($record.revision -ne '8a8883bc17163d06063c26681a91cb13ce41fa73') { throw "Unexpected QualiaPortal revision" }
    if ($record.sourceOverlaySha256 -ne 'e725e881b3af93ad56f8af9624c62cbe63c1fc7f3a9abeaeb30fc5db2327dacb') { throw "Unexpected native WebGL2 implementation" }
    foreach ($file in @('pkg/qualia/qualia.js','pkg/qualia/qualia_bg.wasm','js/qualia-shell.js','js/ambient-viz.js','js/qualia-debug.js','js/wasm-fetch.js','LICENSE')) {
        if ((Get-AtlasSha256 (Join-Path $PortalRuntime $file)) -ne $record.files.$file) { throw "Runtime hash differs for $file" }
    }
    Copy-Tree $PortalRuntime $runtime
} else {
    & python -B (Join-Path $root 'web/build-portal.py') --repository $QualiaRepo --output $runtime
    if ($LASTEXITCODE -ne 0) { throw "Could not build the Medical Atlas QualiaPortal reader" }
}
foreach ($page in @('demo.html','web/demo.html')) {
    $pagePath = Join-Path $target $page
    $pageText = [IO.File]::ReadAllText($pagePath).Replace('<html lang="en">','<html lang="en" data-portal-shell="qualia-runtime/js/qualia-shell.js">')
    [IO.File]::WriteAllText($pagePath, $pageText, [Text.UTF8Encoding]::new($false))
}
# Flattened landing page and original /web/ entry point share the same distribution.
$htmlPath = Join-Path $target 'index.html'
$html = [IO.File]::ReadAllText($htmlPath).Replace('href="../','href="./').Replace('src="../','src="./')
[IO.File]::WriteAllText($htmlPath, $html, [Text.UTF8Encoding]::new($false))
# Earlier QualiaDB consumers use these three paths.
Copy-Item -LiteralPath (Join-Path $dist 'containers\human-welfare.hmc') -Destination $target -Force
Copy-Item -LiteralPath (Join-Path $dist 'manifest.json') -Destination $target -Force
Copy-Tree (Join-Path $dist 'members\human') (Join-Path $target 'export\human')
& python -B (Join-Path $root 'web/atlas_inventory.py') --site-root $target
if ($LASTEXITCODE -ne 0) { throw "Imported inventory differs from Medical Atlas. Check that the four large Git LFS files are hydrated." }
Write-Output "Imported the Medical Atlas distribution and viewer into $target"
exit 0
