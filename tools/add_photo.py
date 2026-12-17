"""Turn a product photo into a web-ready image in img/.
Usage:  python3 tools/add_photo.py <photo file> <new name>     e.g.  python3 tools/add_photo.py upload.jpg b22
Refuses to overwrite an existing image (other products may be using it). Run with --next <letter> to get the next free name."""
import sys, pathlib, re
from PIL import Image, ImageOps
IMG = pathlib.Path(__file__).resolve().parent.parent / "img"
if len(sys.argv) == 3 and sys.argv[1] == "--next":
    pre = sys.argv[2]; nums = [int(m.group(1)) for f in IMG.glob(f"{pre}*.webp") if (m := re.fullmatch(rf"{pre}(\d+)", f.stem))]
    print(f"{pre}{(max(nums) if nums else 0) + 1:02d}"); sys.exit()
src, name = sys.argv[1], sys.argv[2]
out = IMG / f"{name}.webp"
if out.exists(): sys.exit(f"STOP: img/{name}.webp already exists and may be used by another product. Pick a new name (try --next).")
im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
w, h = im.size; s = min(1, 1100 / max(w, h))
im.resize((round(w * s), round(h * s)), Image.LANCZOS).save(out, "WEBP", quality=82)
print("saved", out.relative_to(IMG.parent), im.size)
