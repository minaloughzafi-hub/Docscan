"""يولّد icon.png (إذا لم يوجد) ثم أيقونات أندرويد داخل مجلد android/."""
import os, shutil
from PIL import Image, ImageDraw

def draw_icon(size=512):
    s = size
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * .22), fill="#2563eb")
    x0, y0, x1, y1 = s * .27, s * .17, s * .73, s * .83
    fold = s * .14
    d.polygon([(x0, y0), (x1 - fold, y0), (x1, y0 + fold), (x1, y1), (x0, y1)], fill="white")
    d.polygon([(x1 - fold, y0), (x1, y0 + fold), (x1 - fold, y0 + fold)], fill="#bfdbfe")
    for i, w in enumerate((.36, .36, .24)):
        y = s * (.38 + i * .08)
        d.rounded_rectangle([s * .33, y, s * .33 + s * w, y + s * .025], radius=4, fill="#93c5fd")
    d.rounded_rectangle([s * .18, s * .56, s * .82, s * .6], radius=s * .02, fill="#22c55e")
    return img

if not os.path.exists("icon.png"):
    draw_icon(512).save("icon.png")

res = "android/app/src/main/res"
if os.path.isdir(res):
    src = Image.open("icon.png").convert("RGBA")
    for folder, px in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
        out = f"{res}/mipmap-{folder}"
        os.makedirs(out, exist_ok=True)
        ic = src.resize((px, px), Image.LANCZOS)
        for name in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
            ic.save(f"{out}/{name}")
    shutil.rmtree(f"{res}/mipmap-anydpi-v26", ignore_errors=True)
    print("android icons written")
