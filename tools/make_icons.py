# Gera os ícones do app Android a partir de www/icon-512.png
import os, shutil
from PIL import Image, ImageDraw
res = "android/app/src/main/res"
src = Image.open("www/icon-512.png").convert("RGBA")
sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
shutil.rmtree(f"{res}/mipmap-anydpi-v26", ignore_errors=True)
for d, s in sizes.items():
    folder = f"{res}/mipmap-{d}"
    os.makedirs(folder, exist_ok=True)
    im = src.resize((s, s), Image.LANCZOS)
    im.save(f"{folder}/ic_launcher.png")
    im.save(f"{folder}/ic_launcher_foreground.png")
    mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, s - 1, s - 1], fill=255)
    r = im.copy(); r.putalpha(mask); r.save(f"{folder}/ic_launcher_round.png")
print("icones ok")
