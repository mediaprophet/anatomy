# Cervical spine HMC

The package contains seven separate Holographic 10D v2 leaves with editable VibeScript sources and a cervical motion manifest. Its right-handed coordinate convention is centimetres, +X anatomical left, +Y superior and +Z anterior. Each vertebra has one vertebral foramen and two transverse foramina in this representative anatomy. The C2 dens shares its rim with the superior body surface.

## Build inputs

The original contours and the through-channel walls are specified in [author_cervical_hmc.py](author_cervical_hmc.py). NumPy 2.5.5 and Mapbox Earcut 2.1.0 triangulate the authored cap contours. The generated VibeScript writes the indexed OBJ inside Synth. These OBJ files are local exchange inputs for Synth's provenance-aware sealing step. The package contains the editable Vibe sources and licence contracts for the resulting leaves.

For a new build, use a fresh output directory. The following commands run in PowerShell with the two Python dependencies available and the working directory set to this source directory.

```powershell
$build = '<new build directory>'
$synth = 'C:/github/synth/target-prod/debug/synth.exe'
python author_cervical_hmc.py --out "$build/editable" c1 c2 c3 c4 c5 c6 c7
foreach ($number in 1..7) {
    $level = "c$number"
    & $synth produce --profile files --quality-profile production16 --source "$build/editable/$level-surface.vibe" --out "$build/$level-surface.hmc" --export-dir "$build/$level-surface"
    if ($LASTEXITCODE) { throw "Surface production failed for $level" }
    & $synth convert-3d --source "$build/$level-surface/$level.obj" --out "$build/$level-sealed" --license CC-BY-NC-ND-4.0 --creator 'Timothy Charles Holborn' --attribution 'Copyright (c) 2026 Timothy Charles Holborn. Original Synth-authored cervical anatomy for this Qualia project. CC BY-NC-ND 4.0.' --uri "urn:qualia:anatomy:medical-atlas:cervical:v3:$level"
    if ($LASTEXITCODE) { throw "Provenance sealing failed for $level" }
}
./pack_cervical_hmc.ps1 -BuildDirectory $build -SynthExe $synth
```

The native converter records its sealing timestamp. A strict reopen reproduces a sealed HMC byte for byte. A new provenance seal carries its own timestamp.

## Verification

Run [verify_cervical_hmc.py](verify_cervical_hmc.py) on the seven exported leaves. It follows the typed HOLO payload references, checks the quantized review surfaces for closure and consistent orientation, tests the three channel axes, and traces the three named holes at seven axial heights for each leaf.

Use [verify_cervical_portal.mjs](verify_cervical_portal.mjs) with Node 24, a Qualia docs directory and a local Chrome executable. It serves the export on loopback with the Qualia shell, checks the joint pivots numerically and records browser rendering and animation results. Point `CERVICAL_QUALIA_WASM_DIR` at a compatible local WASM test build when needed. The browser requires a QualiaPortal build that accepts typed field `0x0306`.

```powershell
node verify_cervical_portal.mjs "$build/cervical-spine" C:/github/qualiaDB/docs "$build/runtime-review" 'C:/Program Files/Google/Chrome/Application/chrome.exe'
```

The six parent-child joint controllers demonstrate flexion and extension, axial rotation and lateral bending. C1–C2 has its own pivot near the dens. The motion uses illustrative rigid transforms. Subject-specific ranges, coupled motion, facet contact, intervertebral foramina, attachments, and clinical suitability require expert review. These checks exercise the review mesh. Aperture fidelity under field-only rendering is a separate verification step.
