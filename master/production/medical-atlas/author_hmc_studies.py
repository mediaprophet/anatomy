"""Write editable Synth Vibe recipes from original anatomical profile dimensions."""

import argparse
import json
import math
from pathlib import Path


HEADER = 'requires [capability("capability.invoke")];\n\n'
MANIFOLD = 'hypermedia.manifold.'
JOINT = (0.00, 3.90, 0.00)
CYSTIC_JUNCTION = (0.14, 1.64, 0.12)


def point(values):
    return [round(value, 5) for value in values]


def invoke(name, operation, arguments):
    return f'let {name} = capability.invoke("{MANIFOLD}{operation}", {arguments});\n'


def loft(name, sections, caps=True, smooth=False):
    rings = ',\n    '.join(json.dumps(ring, separators=(',', ':')) for ring in sections)
    interpolation = ', interpolation: "cubic", samples: 4' if smooth else ''
    return invoke(name, 'loft', '{sections: [\n    ' + rings + '\n], caps: ' + str(caps).lower() + interpolation + '}')


def boolean(name, first, second, operation):
    return invoke(name, 'boolean_3d', f'{{a: {first}, b: {second}, op: "{operation}"}}')


def recover_field(name, mesh):
    return (invoke(name + '_field', 'mesh_to_sdf_brick', f'{{mesh: {mesh}, resolution: 32, padding: 0.2}}')
            + invoke(name, 'sdf_brick_to_mesh', f'{{sdf: {name}_field, iso_level: 0.0}}'))


def seal(files):
    lines = [invoke(name + '_10d', 'compile_10d', f'{{mesh: {name}}}') for name in files]
    entries = [f'{{key: "{name.replace("_", "-")}.10d", resource: {name}_10d}}' for name in files]
    return ''.join(lines) + 'let mut asset = {files: [\n    ' + ',\n    '.join(entries) + '\n]};\n'


def horizontal_oval(x, y, z, rx, rz, count=32):
    return [point((x + rx * math.cos(i * math.tau / count), y,
                   z + rz * math.sin(i * math.tau / count))) for i in range(count)]


def atlas_perimeter(height, scale):
    ring = []
    for index in range(64):
        angle = index * math.tau / 64
        lateral, anterior = math.cos(angle), math.sin(angle)
        # Distinguish the broad posterior arch from the anterior arch and widen the transverse processes.
        width = 3.48 + 0.41 * abs(lateral) ** 12
        depth = 2.08 if anterior >= 0 else 2.41
        tubercle = 0.15 * abs(anterior) ** 24
        ring.append(point((scale * width * lateral, height, scale * (depth + tubercle) * anterior)))
    return ring


def write_atlas():
    recipe = HEADER + '// Original adult atlas study. Centimetres, +X left, +Y superior, +Z anterior.\n'
    sections = [atlas_perimeter(y, radius) for y, radius in [(-0.61, 0.84), (-0.43, 0.95), (-0.10, 1.00),
                                                            (0.29, 0.99), (0.58, 0.94), (0.76, 0.83)]]
    recipe += loft('atlas_envelope', sections)
    recipe += loft('vertebral_aperture', [horizontal_oval(0.0, y, 0.08, rx, rz) for y, rx, rz in [
        (-1.1, 1.50, 1.76), (-0.20, 1.46, 1.70), (0.28, 1.44, 1.71), (1.1, 1.51, 1.80)]])
    recipe += boolean('atlas_ring', 'atlas_envelope', 'vertebral_aperture', 'difference')
    previous = 'atlas_ring'
    for suffix, x in [('left', 2.74), ('right', -2.74)]:
        name = suffix + '_transverse_aperture'
        recipe += loft(name, [horizontal_oval(x + dx, y, z, 0.39, 0.42, 24) for y, dx, z in [
            (-1.10, -math.copysign(0.09, x), -0.12), (0.17, 0.0, -0.18),
            (1.10, math.copysign(0.13, x), -0.29)]])
        result = 'atlas_left_open' if suffix == 'left' else 'atlas_cut'
        recipe += boolean(result, previous, name, 'difference')
        previous = result
    recipe += recover_field('atlas_c1', 'atlas_cut')
    return recipe + seal(['atlas_c1'])


def write_atlas_arch():
    recipe = HEADER + '// Original C1 arch study. This isolates the vertebral ring.\n'
    outside = atlas_perimeter(0.0, 1.0)
    profile_sections = []
    for index, (x, _, z) in enumerate(outside):
        angle = index * math.tau / len(outside)
        inside_x = 1.45 * math.cos(angle)
        inside_z = 0.07 + 1.72 * math.sin(angle)
        lateral = abs(math.cos(angle))
        lateral_mass = lateral**9
        superior = 0.30 + 0.51 * lateral_mass
        inferior = 0.24 + 0.26 * lateral_mass
        section = []
        for offset in range(24):
            profile = offset * math.tau / 24
            radial = (1 + math.cos(profile)) / 2
            vertical = math.sin(profile)
            height = (superior if vertical >= 0 else inferior) * vertical
            height -= 0.13 * lateral_mass * max(vertical, 0.0) ** 4
            section.append(point((inside_x + radial * (x - inside_x), height,
                                  inside_z + radial * (z - inside_z))))
        profile_sections.append(section)
    recipe += loft('atlas_arch_study', [*profile_sections, profile_sections[0]], caps=False)
    return recipe + seal(['atlas_arch_study'])


def axis_perimeter(y, scale):
    ring = []
    for index in range(72):
        angle = index * math.tau / 72
        lateral, anterior = math.cos(angle), math.sin(angle)
        width = 2.32 + 0.46 * abs(lateral) ** 18
        arch = 2.13 if anterior >= 0 else 2.00
        # The posterior midline is shallow between the two lobes of the spinous tip.
        spine = max(0.0, -anterior) ** 15
        notch = 0.66 * max(0.0, -anterior) ** 122
        depth = arch + 1.23 * spine - notch
        ring.append(point((width * lateral * scale, y, depth * anterior * scale)))
    return ring


def write_axis():
    recipe = HEADER + '// Original adult axis study. Centimetres, +X left, +Y superior, +Z anterior.\n'
    recipe += loft('axis_envelope', [axis_perimeter(y, scale) for y, scale in [
        (-1.18, 0.67), (-0.98, 0.87), (-0.64, 0.99), (-0.30, 1.00), (0.08, 0.91), (0.47, 0.76)]])
    recipe += loft('axis_vertebral_aperture', [horizontal_oval(0, y, -0.68, rx, rz) for y, rx, rz in [
        (-1.55, 1.22, 0.98), (-0.64, 1.08, 0.92), (0.12, 1.07, 0.89), (0.79, 1.13, 0.89)]])
    recipe += boolean('axis_ring', 'axis_envelope', 'axis_vertebral_aperture', 'difference')
    previous = 'axis_ring'
    for suffix, x in [('left', 1.89), ('right', -1.89)]:
        name = 'axis_' + suffix + '_transverse_aperture'
        recipe += loft(name, [horizontal_oval(x + dx, y, z, 0.29, 0.35, 24) for y, dx, z in [
            (-1.39, -math.copysign(0.13, x), 0.13), (-0.33, 0.0, 0.09),
            (0.73, math.copysign(0.10, x), 0.18)]])
        result = 'axis_left_open' if suffix == 'left' else 'axis_ring_open'
        recipe += boolean(result, previous, name, 'difference')
        previous = result
    recipe += dens_profile()
    recipe += recover_field('axis_body_and_arch', 'axis_ring_open')
    return recipe + seal(['axis_body_and_arch', 'dens'])


def dens_profile():
    return loft('dens', [horizontal_oval(0, y, z, rx, rz) for y, z, rx, rz in [
        (-0.21, 1.02, 0.85, 0.79), (0.12, 1.03, 0.76, 0.65), (0.56, 1.04, 0.59, 0.54),
        (1.02, 1.02, 0.57, 0.51), (1.49, 0.96, 0.49, 0.43), (1.78, 0.90, 0.30, 0.29),
        (1.87, 0.85, 0.14, 0.15)]])


def write_dens():
    return HEADER + '// Original C2 odontoid process study.\n' + dens_profile() + seal(['dens'])


def branch_section(path, index, radius):
    center = path[index]
    previous = path[max(0, index - 1)]
    following = path[min(index + 1, len(path) - 1)]
    tangent = tuple(end - start for start, end in zip(previous, following))
    length = math.sqrt(sum(v * v for v in tangent))
    tangent = tuple(v / length for v in tangent)
    scale = math.hypot(tangent[0], tangent[1])
    first = (-tangent[1] / scale, tangent[0] / scale, 0.0)
    second = (-tangent[2] * first[1], tangent[2] * first[0], scale)

    def vertex(angle, radial):
        return point(value + radial * (math.cos(angle) * one + math.sin(angle) * two)
                     for value, one, two in zip(center, first, second))

    return [vertex(i * math.tau / 24, radius) for i in range(24)]


def tube_recipe(name, path, radii):
    surface = name + '_surface'
    recipe = loft(surface, [branch_section(path, i, radius) for i, radius in enumerate(radii)], caps=False)
    return recipe + invoke(name, 'solidify', f'{{mesh: {surface}, thickness: 0.055, offset: 0.0}}')


def write_biliary():
    recipe = HEADER + '// Original extrahepatic anatomy study. Centimetres, +X left, +Y superior, +Z anterior.\n'
    branches = {
        'right_hepatic_duct': ([(-2.49, 5.34, -0.2), (-1.82, 5.13, -0.17), (-1.0, 4.68, -0.07), JOINT],
                               [0.22, 0.21, 0.20, 0.22]),
        'left_hepatic_duct': ([(2.63, 5.20, -0.16), (1.92, 5.04, -0.12), (1.02, 4.61, -0.01), JOINT],
                              [0.20, 0.20, 0.20, 0.22]),
        'common_hepatic_duct': ([JOINT, (0.07, 3.39, 0.03), (0.15, 2.43, 0.10), CYSTIC_JUNCTION],
                                 [0.27, 0.27, 0.28, 0.29]),
        'cystic_duct': ([(-2.51, 1.99, 0.82), (-2.03, 2.05, 0.71), (-1.34, 2.31, 0.55),
                        (-0.81, 2.25, 0.43), (-0.32, 1.94, 0.26), CYSTIC_JUNCTION],
                       [0.17, 0.17, 0.18, 0.18, 0.19, 0.19]),
        'common_bile_duct': ([CYSTIC_JUNCTION, (0.26, 1.04, 0.03), (0.31, 0.25, -0.39),
                              (0.19, -0.76, -0.75), (-0.23, -1.73, -0.97), (-0.71, -2.44, -1.00)],
                             [0.31, 0.32, 0.32, 0.30, 0.26, 0.19]),
    }
    for name, (path, radii) in branches.items():
        recipe += tube_recipe(name, path, radii)
    recipe += tube_recipe('common_bile_duct_transverse_section', [(0.31, 0.36, -0.33), (0.31, 0.14, -0.45)],
                          [0.32, 0.32])
    gallbladder = [(-3.72, -3.12, 1.86, 0.13, 0.16), (-3.58, -2.94, 1.79, 0.62, 0.54),
                   (-3.52, -2.55, 1.71, 0.97, 0.77), (-3.47, -1.79, 1.58, 1.12, 0.88),
                   (-3.39, -0.91, 1.43, 1.06, 0.79), (-3.24, -0.02, 1.24, 0.83, 0.65),
                   (-3.12, 0.64, 1.09, 0.58, 0.49), (-2.95, 1.21, 0.94, 0.37, 0.33),
                   (-2.69, 1.72, 0.85, 0.25, 0.22), (-2.51, 1.99, 0.82, 0.17, 0.17)]
    cavity = [(x, y, z, max(0.015, rx - 0.08), max(0.015, rz - 0.08)) for x, y, z, rx, rz in gallbladder[1:]]
    cavity.insert(0, (-3.68, -3.03, 1.81, 0.11, 0.12))
    # Loft the outer surface, the collar at the open neck and the reversed inner surface as one shell.
    recipe += loft('gallbladder', [horizontal_oval(*ring) for ring in [*gallbladder, *reversed(cavity)]])
    return recipe + seal([*branches, 'gallbladder', 'common_bile_duct_transverse_section'])


def renal_ring(side, y, center, z, rx, rz, indentation):
    ring = []
    for i in range(48):
        theta = math.tau * i / 48
        lateral, anterior = math.cos(theta), math.sin(theta)
        # On the medial border, the hilar recess tapers away toward both poles.
        recess = indentation * max(0.0, -side * lateral) ** 1.25
        x = side * (center + recess) + rx * lateral
        ring.append(point((x, y, z + rz * anterior)))
    return ring


def write_kidneys():
    recipe = HEADER + '// Original adult paired kidneys. Centimetres, +X left, +Y superior, +Z anterior.\n'
    parts = []
    for side, name, height, length in [(-1, 'right', -0.78, 0.96), (1, 'left', 0.0, 1.0)]:
        renal_name = name + '_kidney'
        recipe += loft(renal_name, [renal_ring(side, y * length + height, x, z, rx, rz, notch)
                                    for y, x, z, rx, rz, notch in [
            (-5.27, 5.13, -0.13, 0.17, 0.20, 0.0), (-4.93, 5.15, -0.12, 0.89, 0.77, 0.0),
            (-4.25, 5.27, -0.08, 1.85, 1.17, 0.03), (-3.10, 5.33, -0.06, 2.34, 1.60, 0.26),
            (-1.81, 5.32, 0.00, 2.64, 1.78, 0.82), (-0.46, 5.24, 0.10, 2.72, 1.94, 1.67),
            (0.84, 5.13, 0.19, 2.69, 1.91, 1.73), (2.21, 4.93, 0.23, 2.58, 1.70, 0.79),
            (3.45, 4.69, 0.25, 2.08, 1.46, 0.23), (4.43, 4.45, 0.24, 1.42, 1.09, 0.0),
            (5.05, 4.35, 0.23, 0.72, 0.61, 0.0), (5.36, 4.32, 0.22, 0.18, 0.20, 0.0)]], smooth=True)
        ureter_name = name + '_proximal_ureter'
        recipe += tube_recipe(ureter_name, [(side * x, y + height, z) for x, y, z in [
            (4.23, 0.37, 0.32), (3.69, -0.42, 0.33), (3.45, -1.36, 0.37),
            (3.48, -2.32, 0.50), (3.59, -3.85, 0.70), (3.59, -5.19, 0.77),
            (3.53, -6.77, 0.98), (3.43, -8.15, 1.05)]], [0.31, 0.28, 0.25, 0.23, 0.21, 0.21, 0.20, 0.19])
        parts.extend((renal_name, ureter_name))
    return recipe + seal(parts)


def write_thyroid():
    recipe = HEADER + '// Original adult neck gland study. Centimetres, +X left, +Y superior, +Z anterior.\n'
    lobes = [('right_thyroid_lobe', -1), ('left_thyroid_lobe', 1)]
    for name, side in lobes:
        recipe += loft(name, [horizontal_oval(side * x, y, z, rx, rz) for x, y, z, rx, rz in [
            (1.52, -2.39, 0.42, 0.13, 0.16), (1.57, -2.20, 0.43, 0.48, 0.46),
            (1.70, -1.66, 0.31, 0.83, 0.75), (1.64, -0.82, 0.27, 0.91, 0.91),
            (1.50, 0.12, 0.29, 0.87, 0.86), (1.39, 0.93, 0.32, 0.67, 0.69),
            (1.24, 1.66, 0.36, 0.49, 0.53), (1.01, 2.21, 0.35, 0.24, 0.31),
            (0.92, 2.36, 0.33, 0.11, 0.13)]])
    recipe += loft('thyroid_isthmus', [horizontal_oval(0.0, y, z, rx, rz) for y, z, rx, rz in [
        (-1.22, 0.96, 0.82, 0.11), (-1.05, 1.01, 1.25, 0.21), (-0.69, 1.02, 1.29, 0.23),
        (-0.32, 0.98, 1.19, 0.18), (-0.18, 0.94, 0.83, 0.10)]])
    recipe += boolean('thyroid_left_bridge', 'left_thyroid_lobe', 'thyroid_isthmus', 'union')
    recipe += boolean('thyroid_gland', 'thyroid_left_bridge', 'right_thyroid_lobe', 'union')
    glands = {
        'left_superior_parathyroid': (1.19, 0.76, -0.41),
        'right_superior_parathyroid': (-1.21, 0.83, -0.42),
        'left_inferior_parathyroid': (1.32, -1.76, -0.36),
        'right_inferior_parathyroid': (-1.44, -1.57, -0.43),
    }
    for name, (x, cy, z) in glands.items():
        recipe += loft(name, [horizontal_oval(x, cy + dy, z, rx, rz, 20) for dy, rx, rz in [
            (-0.32, 0.07, 0.055), (-0.24, 0.17, 0.09), (-0.07, 0.22, 0.12),
            (0.13, 0.21, 0.115), (0.26, 0.13, 0.075), (0.31, 0.06, 0.05)]])
    return recipe + seal(['thyroid_gland', *glands])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    recipes = {'atlas-c1': write_atlas, 'atlas-arch-study': write_atlas_arch, 'axis-c2': write_axis,
               'axis-dens': write_dens, 'extrahepatic-biliary': write_biliary,
               'kidneys-proximal-ureters': write_kidneys, 'thyroid-parathyroids': write_thyroid}
    parser.add_argument('--only', action='append', choices=tuple(recipes))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for name in args.only or recipes:
        with (args.out / (name + '.vibe')).open('x', encoding='utf-8', newline='\n') as output:
            output.write(recipes[name]())


if __name__ == '__main__':
    main()
