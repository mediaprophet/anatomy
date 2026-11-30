param(
    [Parameter(Mandatory = $true)][string] $BuildDirectory,
    [string] $SynthExe = 'C:/github/synth/target-prod/debug/synth.exe',
    [string] $Name = 'cervical-spine'
)
$ErrorActionPreference = 'Stop'
$build = (Resolve-Path -LiteralPath $BuildDirectory).Path
$motionDir = Join-Path $build "$Name-motion"
$recipePath = Join-Path $build "editable/$Name.vibe"
$utf8 = [Text.UTF8Encoding]::new($false)

$createdPaths = @($recipePath, $motionDir, "$motionDir.hmc",
    (Join-Path $build "$Name.hmc"), (Join-Path $build $Name), (Join-Path $build "$Name.html"))
foreach ($path in $createdPaths) {
    if (Test-Path -LiteralPath $path) { throw "Create-only path already exists: $path" }
}

$files = @(
    @{ Key = 'cervical-motion.json'; Kind = 'json'; Path = (Join-Path $motionDir 'cervical-motion.json') }
    @{ Key = 'cervical-review.html'; Kind = 'html'; Path = (Join-Path $PSScriptRoot 'cervical-review.html') }
    @{ Key = 'cervical-poses.mjs'; Kind = 'js'; Path = (Join-Path $PSScriptRoot 'cervical-poses.mjs') }
    @{ Key = 'cervical-viewer.mjs'; Kind = 'js'; Path = (Join-Path $PSScriptRoot 'cervical-viewer.mjs') }
    @{ Key = 'authoring/cervical-motion.vibe'; Kind = 'vibe'; Path = (Join-Path $PSScriptRoot 'cervical-motion.vibe') }
)
foreach ($number in 1..7) {
    $level = "c$number"
    $files += @(
        @{ Key = "$level.10d"; Kind = '10d'; Path = (Join-Path $build "$level-sealed/$level-archetype.10d") }
        @{ Key = "authoring/$level-surface.vibe"; Kind = 'vibe'; Path = (Join-Path $build "editable/$level-surface.vibe") }
        @{ Key = "authoring/$level-license-contract.json"; Kind = 'json'; Path = (Join-Path $build "$level-sealed/.synth/license-contract.json") }
    )
}
& $SynthExe produce --profile files --quality-profile production16 --source (Join-Path $PSScriptRoot 'cervical-motion.vibe') --out "$motionDir.hmc" --export-dir $motionDir
if ($LASTEXITCODE) { throw 'Synth could not produce the cervical motion manifest' }

$entries = foreach ($file in $files) {
    if (!(Test-Path -LiteralPath $file.Path -PathType Leaf)) { throw "Missing input $($file.Path)" }
    '    {key:"' + $file.Key + '",kind:"' + $file.Kind + '",input:"' + $file.Key + '"}'
}
$text = "let mut asset = {files:[`n" + ($entries -join ",`n") + "`n]};`n"
[IO.File]::WriteAllText($recipePath, $text, $utf8)
$inputs = foreach ($file in $files) { '--input'; $file.Key; $file.Kind; $file.Path }
& $SynthExe produce --profile files --quality-profile production16 --source $recipePath @inputs --out (Join-Path $build "$Name.hmc") --export-dir (Join-Path $build $Name) --present (Join-Path $build "$Name.html")
if ($LASTEXITCODE) { throw 'Synth could not package the cervical spine' }
