"""Derive one static GLB component, retaining its named node and inherited frame."""
import argparse
import json
from pathlib import Path
import struct

JSON_CHUNK = 0x4E4F534A


def isolate(source, expected_label, target, geometry_only=False):
    data = source.read_bytes()
    magic, version, length, json_length, chunk = struct.unpack_from("<4s4I", data)
    if (magic, version, length, chunk) != (b"glTF", 2, len(data), JSON_CHUNK):
        raise ValueError("Expected GLB 2 with an embedded JSON chunk")
    doc = json.loads(data[20:20 + json_length])
    if any("uri" in buffer for buffer in doc.get("buffers", [])):
        raise ValueError("Reference uses external buffers")
    nodes = doc["nodes"]
    matches = [i for i, node in enumerate(nodes)
               if "mesh" in node and node.get("extras", {}).get("label") == expected_label]
    if len(matches) != 1:
        raise ValueError(f"Expected one component named {expected_label!r}, got {len(matches)}")
    candidates = {}
    for i, node in enumerate(nodes):
        for child in node.get("children", []):
            candidates.setdefault(child, []).append(i)
    current = matches[0]
    branch = [current]
    while current in candidates:
        parents = candidates[current]
        if len(parents) != 1 or parents[0] in branch:
            raise ValueError("Ambiguous component frame")
        current = parents[0]
        branch.append(current)
    scene = doc["scenes"][doc.get("scene", 0)]
    if branch[-1] not in scene["nodes"]:
        raise ValueError("Component is outside the default scene")
    mesh = doc["meshes"][nodes[matches[0]]["mesh"]]
    if any("targets" in primitive for primitive in mesh["primitives"]):
        raise ValueError("Animated deformation requires separate admission")
    if geometry_only:
        for primitive in mesh["primitives"]:
            if primitive.get("extensions") or primitive.get("mode", 4) != 4:
                raise ValueError("Expected uncompressed indexed triangles")
            attribute = primitive["attributes"]["POSITION"]
            primitive["attributes"] = {"POSITION": attribute}
            primitive.pop("material", None)
    new_nodes = []
    for i, index in enumerate(reversed(branch)):
        node = nodes[index]
        if "skin" in node or "weights" in node:
            raise ValueError("Animated deformation requires separate admission")
        fields = {key: node[key] for key in ("name", "extras", "matrix", "translation", "rotation", "scale") if key in node}
        if i == len(branch)-1:
            fields["mesh"] = 0
        else:
            fields["children"] = [i+1]
        new_nodes.append(fields)
    doc.update(nodes=new_nodes, meshes=[mesh], scene=0, scenes=[{"nodes":[0]}])
    doc.pop("animations", None)
    doc.pop("skins", None)
    encoded = json.dumps(doc, ensure_ascii=False, separators=(",", ":")).encode()
    encoded += b" " * (-len(encoded) % 4)
    tail = data[20+json_length:]
    out = struct.pack("<4s4I", b"glTF", 2, 20+len(encoded)+len(tail), len(encoded), JSON_CHUNK)
    with target.open("xb") as handle:
        handle.write(out + encoded + tail)
    print(f"Isolated node {matches[0]} from {source.name} as {target.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("label")
    parser.add_argument("out", type=Path)
    parser.add_argument("--geometry-only", action="store_true")
    args = parser.parse_args()
    isolate(args.source, args.label, args.out, args.geometry_only)
