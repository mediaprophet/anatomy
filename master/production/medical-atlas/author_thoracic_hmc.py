"""Generate editable Synth VibeScript for the original T1–T12 geometry."""

import argparse
from dataclasses import dataclass
import json
from math import exp, pi, sin
from pathlib import Path

from author_cervical_hmc import oval, smooth_perimeter, triangulate


@dataclass(frozen=True)
class Vertebra:
    body_width: float
    body_depth: float
    body_height: float
    canal_width: float
    transverse_span: float
    spine_length: float
    spine_drop: float


# Rounded adult reference dimensions in cm. The contours and surface
# transitions are authored independently of any specimen geometry.
LEVELS = {
    't1': Vertebra(3.30, 2.13, 1.92, 1.98, 6.03, 2.10, .71),
    't2': Vertebra(3.22, 2.18, 1.95, 1.87, 6.26, 2.24, .88),
    't3': Vertebra(3.25, 2.24, 2.06, 1.76, 6.24, 2.40, 1.08),
    't4': Vertebra(3.27, 2.31, 2.13, 1.64, 6.03, 2.54, 1.28),
    't5': Vertebra(3.31, 2.39, 2.21, 1.58, 5.81, 2.68, 1.45),
    't6': Vertebra(3.44, 2.45, 2.28, 1.62, 5.67, 2.77, 1.54),
    't7': Vertebra(3.58, 2.52, 2.33, 1.66, 5.54, 2.68, 1.50),
    't8': Vertebra(3.74, 2.58, 2.37, 1.69, 5.40, 2.49, 1.31),
    't9': Vertebra(3.91, 2.66, 2.42, 1.74, 5.21, 2.27, 1.04),
    't10': Vertebra(4.05, 2.72, 2.49, 1.79, 4.96, 2.06, .74),
    't11': Vertebra(4.18, 2.82, 2.56, 1.84, 4.52, 1.85, .42),
    't12': Vertebra(4.35, 2.94, 2.67, 1.93, 4.48, 1.66, .21),
}
CANAL_Z = -0.62
ALPHAS = (0, .08, .19, .32, .46, .60, .73, .85, .94, 1)


def profile(level):
    dimensions = LEVELS[level]
    number = int(level[1:])
    body = dimensions.body_width / 2
    front = dimensions.body_depth + .18
    arm = dimensions.transverse_span / 2
    back = -1.39 - dimensions.spine_length
    posterior_base = -1.64
    tip_width = .12 + max(0, number - 8) * .065
    arm_front = -.73 if number < 11 else -.52
    right = [
        (0, front), (.28 * body, front - .02), (.61 * body, front - .20),
        (.89 * body, front - .52), (body, front - .95), (.99 * body, .89),
        (.89 * body, .48), (.79 * body, .15), (.84 * body, -.25),
        (.71 * arm, arm_front + .22), (.91 * arm, arm_front + .09),
        (arm, arm_front - .18), (.96 * arm, arm_front - .47),
        (.80 * arm, arm_front - .58), (.62 * arm, -1.35),
        (.48 * arm, -1.72), (.34 * arm, -1.89),
        (.47, posterior_base - .63), (.33, back + .47),
        (tip_width, back + .07), (0, back),
    ]
    outside = list(reversed(smooth_perimeter(right)))
    canal = oval(0, CANAL_Z, dimensions.canal_width / 2, .61 + number * .014, 56)
    return outside, list(reversed(canal))


def gaussian(x, z, center_x, center_z, sigma_x, sigma_z):
    return exp(-((x - center_x) / sigma_x)**2 - ((z - center_z) / sigma_z)**2)


def heights(level, x, z):
    dimensions = LEVELS[level]
    number = int(level[1:])
    side = abs(x)
    body = dimensions.body_height / 2
    body_share = 1 / (1 + exp(-(z - .28) * 5))
    spine_share = max(0, min(1, (-z - 1.58) / dimensions.spine_length))
    spine_share *= exp(-(side / .63)**2)
    center = -dimensions.spine_drop * spine_share
    thickness = .39 + (body - .39) * body_share
    thickness -= .13 * spine_share
    arm = dimensions.transverse_span / 2
    facet = gaussian(side, z, .47 * arm, -1.14, .31, .36)
    endplate = gaussian(x, z, 0, 1.31, dimensions.body_width * .30, .72)
    rib_tubercle = gaussian(side, z, .87 * arm, -.96 if number < 11 else -.71, .36, .43)
    return (center - thickness - .56 * facet + .09 * endplate,
            center + thickness + .55 * facet + .12 * rib_tubercle - .08 * endplate)


def lateral_costal_landmarks(level):
    number = int(level[1:])
    dimensions = LEVELS[level]
    flank = dimensions.body_width * .45
    body_facet = 'superior-costal-facet' if number == 1 or number >= 10 else 'superior-costal-demifacet'
    groups = [
        (body_facet, flank, dimensions.body_height * .31, .45),
        ('transverse-process', dimensions.transverse_span * .48, 0.0, -.95),
        ('superior-articular-process', dimensions.transverse_span * .235, .78, -1.14),
        ('inferior-articular-process', dimensions.transverse_span * .235, -.78, -1.14),
        ('pedicle', dimensions.canal_width * .54, 0.0, -.09),
        ('lamina', dimensions.canal_width * .40, -.24, -1.55),
    ]
    if number <= 8:
        groups.append(('inferior-costal-demifacet', flank, -dimensions.body_height * .37, .48))
    if number <= 10:
        groups.append(('costotransverse-facet', dimensions.transverse_span * .44, .04, -.65))
    return groups


def render_points(level, loops, alpha):
    points = []
    number = int(level[1:])
    body = LEVELS[level]
    for ring, boundary in enumerate(loops):
        taper = .956 + .044 * sin(pi * alpha) if ring == 0 else 1.0
        for x, z in boundary:
            x *= taper
            z *= taper
            lower, upper = heights(level, x, z)
            y = lower + (upper - lower) * alpha
            if ring == 0:
                side = abs(x)
                flank = body.body_width * .45
                rib_z = .41
                upper_facet = exp(-((side - flank) / .35)**2 - ((z - rib_z) / .38)**2
                                  - ((y - body.body_height * .31) / .31)**2)
                lower_facet = exp(-((side - flank) / .33)**2 - ((z - rib_z) / .36)**2
                                  - ((y + body.body_height * .39) / .28)**2) if number <= 8 else 0
                width = .13 * upper_facet + .11 * lower_facet
                x -= width if x >= 0 else -width
            points.append((x, y, z))
    return points


def mesh(level):
    loops = profile(level)
    first, width = len(loops[0]), sum(map(len, loops))
    faces = []
    vertices = [p for alpha in ALPHAS for p in render_points(level, loops, alpha)]
    for end, start in ((first, 0), (width, first)):
        for layer in range(len(ALPHAS) - 1):
            for index in range(start, end):
                a = layer * width + index
                b = layer * width + (start if index + 1 == end else index + 1)
                faces.extend(((a, a + width, b + width), (a, b + width, b)))
    layers = len(ALPHAS) - 1
    for side, offset in enumerate((0, width * layers)):
        for indices in triangulate(vertices[offset:offset + width], [first, width], bool(side)):
            a, b, c = (offset + index for index in indices)
            x, y, z = (sum(vertices[i][axis] for i in (a, b, c)) / 3 for axis in range(3))
            center = len(vertices)
            vertices.append((x, .30 * y + .70 * heights(level, x, z)[side], z))
            faces.extend(((a, b, center), (b, c, center), (c, a, center)))
    return vertices, faces


def surface_landmarks(level, vertices):
    def snap(target):
        return list(min(vertices, key=lambda point: sum((x - y)**2 for x, y in zip(point, target))))
    body = LEVELS[level]
    landmarks = {
        'vertebral-body-anterior': snap((0, 0, body.body_depth + .18)),
        'superior-endplate': snap((0, body.body_height / 2, 1.37)),
        'inferior-endplate': snap((0, -body.body_height / 2, 1.37)),
        'spinous-process-tip': snap((0, -body.spine_drop, -1.39 - body.spine_length)),
    }
    for label, x, y, z in lateral_costal_landmarks(level):
        landmarks[f'left-{label}'] = snap((x, y, z))
        landmarks[f'right-{label}'] = snap((-x, y, z))
    return landmarks


def recipe(level, vertices, faces):
    commands = ''.join(f'v {x:.5f} {y:.5f} {z:.5f}\n' for x, y, z in vertices)
    commands += ''.join(f'f {a+1} {b+1} {c+1}\n' for a, b, c in faces)
    return (f'// Original {level.upper()} anatomy in centimetres, +X left, +Y superior, +Z anterior.\n'
            f'let surface = {json.dumps(commands)};\n'
            f'let mut asset = {{files:[{{key:"{level}.obj",kind:"obj",text:surface}}]}};\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    catalogue = {}
    for level in LEVELS:
        vertices, faces = mesh(level)
        (args.out / f'{level}-surface.vibe').write_text(recipe(level, vertices, faces), encoding='utf-8')
        catalogue[level] = {'surfaceLandmarksCm': surface_landmarks(level, vertices),
                            'canalAxisXzCm': [0, CANAL_Z]}
    anatomy = json.dumps({'schema': 'qualia.anatomy.thoracic-landmarks/v1',
                         'axisConvention': ['left', 'superior', 'anterior'],
                         'scope': 'Representative adult authored bone geometry; landmarks await expert registration',
                         'parts': catalogue}, indent=2)
    (args.out / 'thoracic-landmarks.vibe').write_text(
        f'let landmarks = {json.dumps(anatomy)};\n'
        'let mut asset = {files:[{key:"thoracic-landmarks.json",kind:"json",text:landmarks}]};\n', encoding='utf-8')


if __name__ == '__main__':
    main()
