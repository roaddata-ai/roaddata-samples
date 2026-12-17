"""Quickstart, no sign-in: download the labeled sidewalk frames (COCO JSON) from
Amazon S3, count the boxes per class, and draw them on one frame per split.

    python examples/sidewalks_coco_quickstart.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fetch import fetch  # noqa: E402

COLORS = {"person": "#ff4d4d", "bicycle": "#ffd400", "wheelchair": "#3ddc84",
          "traffic cone": "#ff9f1a", "scaffolding": "#4da6ff"}

root = fetch("sidewalks-coco")
out = Path(__file__).resolve().parents[1] / "out"
out.mkdir(exist_ok=True)

for split in ("train", "valid", "test"):
    coco = json.loads((root / split / "_annotations.coco.json").read_text())
    names = {c["id"]: c["name"] for c in coco["categories"]}
    per_class = Counter(names[a["category_id"]] for a in coco["annotations"])
    print(f"{split:5s}  images {len(coco['images']):3d}  boxes {sum(per_class.values()):4d}  "
          + ", ".join(f"{k} {v}" for k, v in sorted(per_class.items())))

    # Draw the frame with the most boxes in this split.
    by_image = Counter(a["image_id"] for a in coco["annotations"])
    image_id = by_image.most_common(1)[0][0]
    info = next(i for i in coco["images"] if i["id"] == image_id)
    im = Image.open(root / split / info["file_name"]).convert("RGB")
    draw = ImageDraw.Draw(im)
    for a in coco["annotations"]:
        if a["image_id"] != image_id:
            continue
        x, y, w, h = a["bbox"]
        name = names[a["category_id"]]
        draw.rectangle([x, y, x + w, y + h], outline=COLORS.get(name, "white"), width=3)
        draw.text((x + 3, y + 2), name, fill=COLORS.get(name, "white"))
    dest = out / f"sidewalks_{split}_{Path(info['file_name']).stem}.jpg"
    im.save(dest, quality=90)
    print(f"       drew {by_image[image_id]} boxes -> {dest.relative_to(out.parent)}")
