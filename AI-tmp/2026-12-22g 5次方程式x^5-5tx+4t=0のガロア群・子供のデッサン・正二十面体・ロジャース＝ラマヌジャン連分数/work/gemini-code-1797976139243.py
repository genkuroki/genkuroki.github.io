import hashlib, os, shutil
from PIL import Image

targets = {
    "V2": (1024, 855),
    "V3": (1024, 630),
    "V4": (1024, 615),
    "V5": (1024, 660),
    "V6": (1024, 670),
    "V7": (1024, 804),
    "V8": (1024, 758),
}

os.makedirs("images", exist_ok=True)
found = []
for fn in sorted(os.listdir(".")):
    if fn.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
        try:
            with Image.open(fn) as im:
                fmt = im.format  # 'PNG' or 'JPEG'
                w, h = im.size
        except Exception:
            continue
        with open(fn, "rb") as f:
            sha = hashlib.sha256(f.read()).hexdigest()[:12]
        found.append((fn, fmt, w, h, sha))
        print(f"{fn}: format={fmt}, size={w}x{h}, ratio={w/h:.3f}, sha256={sha}")

# PNG優先でV2..V8へ正規化コピー
for key, (tw, th) in targets.items():
    matches = [x for x in found if (x[2], x[3]) == (tw, th)]
    matches.sort(key=lambda x: 0 if x[1] == "PNG" else 1)
    if matches:
        src, fmt, w, h, _ = matches[0]
        ext = ".png" if fmt == "PNG" else ".jpg"
        dst = os.path.join("images", f"{key}{ext}")
        shutil.copy2(src, dst)
        print(f"Mapped {key} <- {src} -> {dst}")