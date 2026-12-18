"""Check rendered proof frames and review records. Never renders or approves art."""
import argparse
import hashlib
import json
from pathlib import Path

FIELDS = ("story", "depth", "light", "pose", "finish")
REFERENCE = Path(__file__).resolve().parents[1] / "experiments/file07/reference"


def inspect_frames(folder, count):
    from PIL import Image, ImageStat

    if count < 1:
        raise ValueError("Expected at least one shot")
    seen = {}
    frames = {}
    for index in range(1, count + 1):
        frame = folder / f"{index}.png"
        with Image.open(frame) as im:
            if im.format != "PNG" or im.size != (1920, 1080):
                raise ValueError(f"{frame}: export a 1920x1080 PNG")
            im.load()
            if im.convert("RGBA").getchannel("A").getextrema()[0] != 255:
                raise ValueError(f"{frame}: composite the frame before review")
            rgb = im.convert("RGB")
            if max(ImageStat.Stat(rgb).stddev) < 1:
                raise ValueError(f"{frame}: empty or nearly flat")
            digest = hashlib.sha256(rgb.tobytes()).hexdigest()
            if digest in seen:
                raise ValueError(f"{frame}: identical to {seen[digest]}, select a distinct story beat")
            seen[digest] = frame.name
        frames[frame.name] = dict(sha256=digest, reference="", **dict.fromkeys(FIELDS, ""))
    return frames


def check(folder, count, prepare=False):
    frames = inspect_frames(folder, count)
    report = folder / "review.json"
    if prepare:
        with report.open("x", encoding="utf-8") as f:
            json.dump(frames, f, indent=2)
        print(f"Pending visual review in {report}")
        return
    data = json.loads(report.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.keys() != frames.keys():
        raise ValueError("Review must cover exactly the requested frames")
    for name, record in data.items():
        if not isinstance(record, dict) or record.get("sha256") != frames[name]["sha256"]:
            raise ValueError(f"{name}: review missing or stale")
        ref = record.get("reference")
        if ref not in [f"v{i}.jpg" for i in range(1, 6)] or not (REFERENCE / ref).is_file():
            raise ValueError(f"{name}: select a File 07 reference")
        for field in FIELDS:
            note = record.get(field)
            if not isinstance(note, str) or len(set(note.lower().split())) < 4:
                raise ValueError(f"{name}: describe the visible {field} evidence")
    print(f"Review records match {count} frames. Artistic judgment remains manual.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--count", required=True, type=int)
    p.add_argument("--prepare", action="store_true")
    args = p.parse_args()
    try:
        check(args.folder, args.count, args.prepare)
    except (OSError, ValueError) as exc:
        p.exit(1, f"Review blocked: {exc}\n")
