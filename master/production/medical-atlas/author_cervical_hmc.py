"""Author Synth recipes for seven original cervical contour models.

Mapbox Earcut supplies cap connectivity for the authored contours. The Vibe
recipes write the indexed surfaces in Synth and exchange them between Synth
sessions as OBJ. The final session seals the 10D leaves and retains the source.
No specimen mesh or segmentation is an input.
"""

import argparse
import json
from math import cos, exp, pi, sin, tau
from pathlib import Path


LEVELS = {
    'c1': (3.73, 2.13, 2.38, -0.42, 0.45, 0.05, 1.48, 1.64, 2.65, -0.12, 0.36, 0.37),
    'c2': (2.73, 2.04, 2.88, -0.94, 0.55, -0.59, 1.06, 0.86, 1.98, 0.02, 0.33, 0.33),
    'c3': (2.43, 1.79, 2.35, -0.57, 0.61, -0.44, 1.01, 0.78, 1.83, 0.02, 0.30, 0.33),
    'c4': (2.48, 1.87, 2.41, -0.62, 0.65, -0.47, 1.04, 0.80, 1.86, 0.06, 0.30, 0.34),
    'c5': (2.54, 1.94, 2.49, -0.67, 0.68, -0.49, 1.06, 0.81, 1.91, 0.10, 0.31, 0.35),
    'c6': (2.72, 2.05, 2.65, -0.72, 0.73, -0.52, 1.08, 0.85, 2.01, 0.13, 0.33, 0.37),
    'c7': (2.80, 2.13, 3.22, -0.79, 0.78, -0.55, 1.12, 0.88, 2.12, 0.09, 0.26, 0.29),
}

SHELL_LEVELS = (0.0, 0.14, 0.32, 0.53, 0.74, 0.90, 1.0)
CHANNELS = ('vertebral', 'left-transverse', 'right-transverse')


def oval(cx, cz, rx, rz, count, phase=0.0):
    return [(cx + rx * cos(tau * i / count + phase), cz + rz * sin(tau * i / count + phase))
            for i in range(count)]


def smooth_perimeter(right):
    points = [*right, *((-x, z) for x, z in reversed(right[1:-1]))]
    perimeter = []
    for index in range(len(points)):
        a, b, c, d = [points[i % len(points)] for i in range(index - 1, index + 3)]
        for step in range(4):
            t = step / 4
            perimeter.append(tuple(
                0.5 * (2 * start + (end - prev) * t +
                       (2 * prev - 5 * start + 4 * end - following) * t**2 +
                       (-prev + 3 * start - 3 * end + following) * t**3)
                for prev, start, end, following in zip(a, b, c, d)
            ))
    return perimeter


def contours(level):
    width, front, back, _, _, stem, canal_x, canal_z, lateral, lateral_z, radius_x, radius_z = LEVELS[level]
    if level == 'c1':
        right = [(0, front), (0.38, 2.01), (0.94, 1.82), (1.46, 1.62),
                 (1.89, 1.47), (2.21, 1.35), (2.48, 0.82), (3.10, 0.57),
                 (width, 0.20), (width - 0.03, -0.25), (3.23, -0.59),
                 (2.67, -0.72), (2.30, -0.94), (1.95, -1.62),
                 (1.44, -2.05), (0.68, -2.26), (0, -back)]
    else:
        tip = -back
        tail = [(0.26, tip + 0.07), (0, tip)] if level == 'c7' else [(0.29, tip), (0, tip + 0.27)]
        right = [(0, front), (0.61, front - 0.02), (1.16, front - 0.17),
                 (1.48, front - 0.45), (1.44, 1.06), (1.78, 0.87),
                 (lateral + 0.36, 0.79), (width - 0.02, 0.51), (width, 0.17),
                 (width - 0.035, -0.03), (width - 0.01, -0.37), (width - 0.20, -0.64),
                 (lateral - 0.08, -0.72), (lateral - 0.26, -1.07),
                 (1.34, -1.50), (0.83, -1.74), (0.48, -1.88), *tail]
    holes = [oval(0.0, stem, canal_x, canal_z, 44, 0.02),
             oval(lateral, lateral_z, radius_x, radius_z, 24, 0.06),
             oval(-lateral, lateral_z, radius_x, radius_z, 24, 0.09)]
    # The outer contour and each opening use opposite winding.
    return [list(reversed(smooth_perimeter(right))), *(list(reversed(hole)) for hole in holes)]


def heights(level, x, z):
    _, _, _, lower, upper, _, _, _, lateral, lateral_z, _, _ = LEVELS[level]
    if level == 'c1':
        mass = exp(-((abs(x) - 1.98) / 1.05)**2 - ((z - 0.04) / 1.28)**2)
        facet = exp(-((abs(x) - 1.89) / 0.48)**2 - ((z - 0.21) / 0.78)**2)
        groove = exp(-((abs(x) - 1.64) / 0.64)**2 - ((z + 1.41) / 0.32)**2)
        return -0.29 - 0.19 * mass, 0.29 + 0.45 * mass - 0.15 * facet - 0.10 * groove
    articular = exp(-((abs(x) - (lateral - 0.37)) / 0.58)**2 - ((z + 0.60) / 0.60)**2)
    lateral_opening = exp(-((abs(x) - lateral) / 0.66)**2 - ((z - lateral_z) / 0.62)**2)
    posterior = max(0.0, min(1.0, (-z - 1.35) / 1.05))
    arch = exp(-((z + 1.55) / 0.53)**2)
    return (lower + 0.12 * lateral_opening + 0.19 * arch - 0.19 * posterior,
            upper + 0.25 * articular - 0.16 * lateral_opening - 0.19 * arch - 0.31 * posterior)


def make_section(level, loops, alpha):
    points = []
    centers = [(0, 0), (0, LEVELS[level][5]), (LEVELS[level][8], LEVELS[level][9]),
               (-LEVELS[level][8], LEVELS[level][9])]
    for ring_id, ring in enumerate(loops):
        cx, cz = centers[ring_id]
        factor = (0.94 + 0.06 * sin(alpha * pi)) if ring_id == 0 else 1.0
        for x, z in ring:
            bottom, top = heights(level, x, z)
            tilt = (alpha - 0.5) * 0.12 if ring_id >= 2 else 0.0
            points.append((cx + (x - cx) * factor + (tilt if ring_id == 2 else -tilt),
                           bottom + (top - bottom) * alpha,
                           cz + (z - cz) * factor + tilt * 0.70))
    return points


def area(points):
    return sum(a[0] * b[2] - b[0] * a[2] for a, b in zip(points, [*points[1:], points[0]])) / 2


def triangulate(points, ring_ends, is_top):
    import mapbox_earcut
    import numpy

    # Orientation is tested in XZ. A counterclockwise triangle faces inferiorly.
    xz = numpy.array([(x, z) for x, _, z in points], dtype=numpy.float64)
    candidates = mapbox_earcut.triangulate_float64(xz, numpy.array(ring_ends, dtype=numpy.uint32))
    faces = []
    covered = 0.0
    for a, b, c in zip(candidates[0::3], candidates[1::3], candidates[2::3]):
        a, b, c = int(a), int(b), int(c)
        signed = area([points[a], points[b], points[c]])
        if abs(signed) < 1e-8:
            raise ValueError('Degenerate end-cap triangle')
        covered += abs(signed)
        faces.append((a, c, b) if (signed > 0) == is_top else (a, b, c))
    bounds = [0, *ring_ends]
    projected = [abs(area(points[start:end])) for start, end in zip(bounds[:-1], bounds[1:])]
    if abs(covered - (projected[0] - sum(projected[1:]))) > 1e-5:
        raise ValueError('Cap area differs from the perimeter minus the specified openings')
    return faces


def mesh_inputs(level):
    loops = contours(level)
    ring_ends = [sum(len(ring) for ring in loops[:index]) for index in range(1, 5)]
    ring_size = ring_ends[-1]
    points = [vertex for alpha in SHELL_LEVELS for vertex in make_section(level, loops, alpha)]
    lower = points[:ring_size]
    upper = points[-ring_size:]
    bottom_faces = triangulate(lower, ring_ends, False)
    extra_points = []
    extra_faces = []
    top_ends = list(ring_ends)
    if level == 'c2':
        dens_profiles = [(0.53, 1.07, 0.59, 0.54), (0.79, 1.09, 0.57, 0.52),
                         (1.16, 1.04, 0.51, 0.46), (1.52, 0.99, 0.42, 0.39), (1.78, 0.92, 0.23, 0.25),
                         (1.86, 0.88, 0.11, 0.13)]
        for height, z, rx, rz in dens_profiles:
            extra_points.extend((x, height, zz) for x, zz in oval(0, z, rx, rz, 32, 0.03))
        # The dens shares its base ring with a hole in the superior body cap.
        top_ends.append(ring_size + 32)
        dens_count = 32
        first = len(points)
        for i in range(len(dens_profiles) - 1):
            for j in range(dens_count):
                a, b = first + i * dens_count + j, first + i * dens_count + (j + 1) % dens_count
                extra_faces.extend(((a, a + dens_count, b + dens_count), (a, b + dens_count, b)))
        terminal = first + len(extra_points) - dens_count
        extra_faces.extend(tuple(terminal + i for i in face) for face in
                           triangulate(extra_points[-dens_count:], [dens_count], True))
    top_offset = len(points) - ring_size
    top_faces = [tuple(top_offset + i for i in face) for face in
                 triangulate([*upper, *extra_points[:32]], top_ends, True)]
    points.extend(extra_points)
    caps = []
    for side, faces in enumerate((bottom_faces, top_faces)):
        for a, b, c in faces:
            x, y, z = (sum(points[i][axis] for i in (a, b, c)) / 3 for axis in range(3))
            target_y = heights(level, x, z)[side]
            center = len(points)
            points.append((x, 0.25 * y + 0.75 * target_y, z))
            caps.extend(((a, b, center), (b, c, center), (c, a, center)))
    return points, ring_ends, [*caps, *extra_faces]


def recipe(level):
    points, ring_ends, caps = mesh_inputs(level)
    edge_pairs = [(index, start if index + 1 == end else index + 1)
                  for start, end in zip([0, *ring_ends[:-1]], ring_ends)
                  for index in range(start, end)]
    ring_size = ring_ends[-1]
    surfaces = []
    for layer in range(len(SHELL_LEVELS) - 1):
        for first, second in edge_pairs:
            a, b = layer * ring_size + first, layer * ring_size + second
            surfaces.extend(((a, a + ring_size, b + ring_size), (a, b + ring_size, b)))

    def lines(faces):
        return ''.join(f'f {i+1} {j+1} {k+1}\n' for i, j, k in faces)

    positions = ''.join(f'v {x:.5f} {y:.5f} {z:.5f}\n' for x, y, z in points)
    wavefront = positions + '# Perforated caps\n' + lines(caps) + '# Outer wall and through-channel walls\n' + lines(surfaces)
    return (f'// Original {level.upper()} anatomy. Centimetres, +X left, +Y superior, +Z anterior.\n'
            '// The cap and wall commands share their rim indices.\n'
            f'let surface = {json.dumps(wavefront)};\n'
            f'let mut asset = {{files:[{{key:"{level}.obj",kind:"obj",text:surface}}]}};\n')


def seal_recipe(levels):
    code = ['requires [capability("capability.invoke")];\n\n']
    for level in levels:
        code.append(f'let {level}_mesh = capability.invoke("hypermedia.manifold.import_mesh", '
                    f'{{input:"{level}.obj", format:"obj"}});\n')
        code.append(f'let {level}_leaf = capability.invoke("hypermedia.manifold.compile_10d", '
                    f'{{mesh:{level}_mesh}});\n')
    entries = [f'{{key:"{level}.10d", resource:{level}_leaf}}' for level in levels]
    return ''.join(code) + 'let mut asset = {files:[\n    ' + ',\n    '.join(entries) + '\n]};\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('levels', choices=list(LEVELS), nargs='+')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    recipes = {level: recipe(level) for level in args.levels}
    for level, source in recipes.items():
        with (args.out / f'{level}-surface.vibe').open('x', encoding='utf-8', newline='\n') as stream:
            stream.write(source)
    with (args.out / 'cervical-leaves.vibe').open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(seal_recipe(args.levels))


if __name__ == '__main__':
    main()
