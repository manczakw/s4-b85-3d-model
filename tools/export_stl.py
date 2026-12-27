#!/usr/bin/env python3
"""Regenerate the full-size, Z-up binary STL from the published GLB."""

import argparse
import json
import math
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POINT = struct.Struct("<3f")
FACET = struct.Struct("<12fH")


def array(model, data, index, kind, component, size):
    """Read the tightly packed arrays used by this model."""
    acc = model["accessors"][index]
    view = model["bufferViews"][acc["bufferView"]]
    if ((acc["type"], acc["componentType"]) != (kind, component)
            or "sparse" in acc or acc.get("normalized") or view["buffer"] != 0
            or view.get("byteStride", size) != size):
        raise ValueError(f"Unsupported accessor {index}")
    start = acc.get("byteOffset", 0)
    end = start + acc["count"] * size
    offset = view.get("byteOffset", 0)
    if start < 0 or end > view["byteLength"] or offset < 0 or offset + end > len(data):
        raise ValueError(f"Accessor {index} out of bounds")
    return data[offset + start:offset + end]


def triangles(model, data, index, origin=(0, 0, 0)):
    node = model["nodes"][index]
    if any(key in node for key in ("matrix", "rotation", "scale", "skin", "extensions")):
        raise ValueError("Bake transforms and instances into the GLB before export")
    x, y, z = (a + b for a, b in zip(origin, node.get("translation", (0, 0, 0))))
    if "mesh" in node:
        for part in model["meshes"][node["mesh"]]["primitives"]:
            if part.get("mode", 4) != 4 or "targets" in part:
                raise ValueError("Expected static indexed triangles")
            positions = array(model, data, part["attributes"]["POSITION"], "VEC3", 5126, 12)
            indices = array(model, data, part["indices"], "SCALAR", 5123, 2)
            # Rotate +90 degrees about X to preserve winding. Round to the
            # actual STL coordinates before computing each facet normal.
            points = [POINT.unpack(POINT.pack(1000*(x+i), -1000*(z+k), 1000*(y+j)))
                      for i, j, k in POINT.iter_unpack(positions)]
            for a, b, c in struct.iter_unpack("<3H", indices):
                yield points[a], points[b], points[c]
    for child in node.get("children", []):
        yield from triangles(model, data, child, (x, y, z))


def normal(a, b, c):
    x, y, z = (p - q for p, q in zip(b, a))
    u, v, w = (p - q for p, q in zip(c, a))
    nx, ny, nz = y*w - z*v, z*u - x*w, x*v - y*u
    length = math.sqrt(nx*nx + ny*ny + nz*nz)
    if not length or not math.isfinite(length):
        raise ValueError("Invalid triangle at STL precision")
    return nx / length, ny / length, nz / length


def build(glb: bytes) -> bytes:
    magic, version, total, size, kind = struct.unpack_from("<4sIII4s", glb)
    if (magic, version, total, kind) != (b"glTF", 2, len(glb), b"JSON"):
        raise ValueError("Expected a glTF 2.0 binary")
    model = json.loads(glb[20:20+size])
    length, kind = struct.unpack_from("<I4s", glb, 20+size)
    data = memoryview(glb)[28+size:]
    if (kind != b"BIN\0" or length != len(data) or len(model["buffers"]) != 1
            or "uri" in model["buffers"][0] or model.get("extensionsRequired")):
        raise ValueError("Expected one embedded buffer with no required extensions")

    result = bytearray(84)
    struct.pack_into("<80s", result, 0, b"Audi S4 B8.5 | millimetres | Z up")
    for root in model["scenes"][model["scene"]]["nodes"]:
        for a, b, c in triangles(model, data, root):
            result.extend(FACET.pack(*normal(a, b, c), *a, *b, *c, 0))
    count = (len(result) - 84) // FACET.size
    if not count:
        raise ValueError("Empty model")
    struct.pack_into("<I", result, 80, count)
    return bytes(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the STL is missing or stale")
    args = parser.parse_args()
    target = ROOT / "s4_b85.stl"
    content = build((ROOT / "s4_b85.glb").read_bytes())
    if args.check:
        if not target.is_file() or target.read_bytes() != content:
            parser.error("Stale or missing STL. Run python3 tools/export_stl.py")
    else:
        target.write_bytes(content)
    count, = struct.unpack_from("<I", content, 80)
    print(f"{target.name}  {count:,} triangles  {len(content):,} bytes")


if __name__ == "__main__":
    main()
