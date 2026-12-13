"""Inspect GLB 2 metadata without executing embedded content or reading external files."""
import argparse
import json
import math
import struct
import sys
from pathlib import Path


def inspect_glb(path):
    with path.open("rb") as stream:
        magic, version, total, size, kind = struct.unpack("<4sIIII", stream.read(20))
        if magic != b"glTF" or version != 2 or kind != 0x4E4F534A:
            raise ValueError("Expected GLB 2 with an initial JSON chunk")
        if total != path.stat().st_size or size > total - 20 or size % 4:
            raise ValueError("Invalid length or alignment")
        if size > 128 * 1024 * 1024:
            raise ValueError("Large JSON chunk, inspect using a dedicated importer")
        doc = json.loads(stream.read(size).decode("utf-8"))
    meshes = doc.get("meshes", [])
    nodes = doc.get("nodes", [])
    skins = doc.get("skins", [])
    acc = doc.get("accessors", [])
    prim = [p for mesh in meshes for p in mesh.get("primitives", [])]
    attrs = [p.get("attributes", {}) for p in prim]
    bound = [n for n in nodes if "mesh" in n and "skin" in n]
    clips = []
    for a in doc.get("animations", []):
        timing = [acc[s["input"]] for s in a.get("samplers", [])]
        duration = None
        if timing and all(v.get("min") and v.get("max") for v in timing):
            t0 = min(v["min"][0] for v in timing)
            t1 = max(v["max"][0] for v in timing)
            if math.isfinite(t1 - t0) and t1 >= t0:
                duration = round(t1 - t0, 6)
        clips.append(dict(name=a.get("name"), seconds=duration,
                          channels=len(a.get("channels", []))))
    return dict(file=path.name, meshes=len(meshes), primitives=len(prim),
                vertices_by_primitive=[acc[x["POSITION"]]["count"] if "POSITION" in x else None for x in attrs],
                primitives_with_skin_attributes=sum("JOINTS_0" in x and "WEIGHTS_0" in x for x in attrs),
                skinned_nodes=len(bound), joints_per_skin=[len(s["joints"]) for s in skins],
                materials=len(doc.get("materials", [])), images=len(doc.get("images", [])),
                external_dependencies=sum("uri" in item and not item["uri"].startswith("data:")
                                          for key in ("buffers", "images") for item in doc.get(key, [])),
                animations=clips)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        report = inspect_glb(args.file)
        sys.stdout.buffer.write((json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError, struct.error) as exc:
        parser.error(str(exc))
