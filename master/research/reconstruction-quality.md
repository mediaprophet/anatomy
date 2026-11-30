# Reconstruction quality notes (SIGGRAPH and related)

How to make the local image-to-mesh path exceptional without changing the QualiaDB `.10d` container. Seal remains `compile_mesh_to_10d_with_extras_and_frames` + SKL1.

## What the current reconstruct does

Multi-view visual hull on a voxel grid, then naive surface nets. That is the conservative silhouette envelope (Laurentini 1994). It cannot recover concavities that never appear on a silhouette (Mesh Strikes Back, 2023: a dented cube and a cube share the same silhouettes). Voxel hulls also quantize (Matusik, Buehler, Raskar, Gortler, McMillan, SIGGRAPH 2000 *Image-Based Visual Hulls*).

## Generate stills as a camera rig

Hull quality is the number of distinct calibrated exterior views. When Grok Imagine produces the subject, change the request per view rather than asking for one pretty picture:

1. One canonical exterior still (identity lock).
2. `image_edit` from that still for anterior, posterior, left, right, superior, inferior, three-quarter — same specimen, solid studio background, unlabeled, no cutaway.
3. Extra orbit angles if the organ has deep grooves (interventricular sulcus, pulmonary veins).
4. Keep cutaways and vascular close-ups as inspection evidence, not hull input.

See `etalon-reconstruct/docs/camera-rig.md`.

## Geometry upgrades (ranked, all still seal to `.10d`)

1. **More views, image-space carving.** Matusik SIGGRAPH 2000: compute the hull in image space along epipolar lines to avoid voxel stairsteps. Photo-hulls (Slabaugh et al.; Sinha, Pollefeys ICCV 2005) then carve *inside* the hull with photo-consistency so the atrioventricular groove appears.
2. **Dual contouring / QEF vertices** (Ju, Losasso, Schaefer, Warren, SIGGRAPH 2002) instead of naive surface nets. Dual Contouring of Signed Distance Data (SIGGRAPH 2025) recovers sharp features from sampled SDF without exact Hermite data. Dual marching cubes gives better-shaped quads than marching cubes.
3. **Screened Poisson** (Kazhdan & Hoppe, SIGGRAPH 2013 / TOG) from oriented samples (hull vertices + view-facing colours/normals). SuGaR (CVPR 2024) and Gaussian Surfels (SIGGRAPH 2024) extract meshes this way after surfels align to the surface. Poisson oversmooths sharp vessel roots; dual contouring keeps them.
4. **Template morph, not hull-as-master, for organs.** Visual hull is a block-in. Exceptional cardiac meshes deform a high-quality atlas (Kong MeshDeformNet 2021; HeartVolMesh; cubic Hermite whole-heart atlas Zhang et al. 2012; CardioDrift 2026 for 4D). Topology, chamber interfaces, and vertex correspondence come from the template; images only pull it onto the specimen. That matches Synth CAD + SKL1 clips.
5. **2D Gaussian Splatting** (Huang et al., SIGGRAPH 2024) when many consistent photos exist: 2D disks + depth/normal regularizers, then TSDF/Poisson mesh. Needs a multi-view set of the kind the camera rig already asks Grok to generate. Hosted grok-imagine-3d remains blocked under ZDR; this is the local alternative.

## Animation

SKL1 is already first-class in `.10d` (section 16). A static organ still carries a looping identity bind clip (counts refuse empty clips). A beating heart should later attach chamber/vessel joints and a cardiac-cycle clip (diastole→systole motors), not a second container format. CardioDrift / MeshDeformNet 4D correspondence is the source of those motors.

## Do not

- Reimplement header/CRC/SKL1 in reconstruct.
- Feed labeled plates or four-chamber cutaways as hull silhouettes.
- Treat a single generated hero still as a 3D capture.
