import os
# Lightmap: float irradiance -> light denoise -> /4 range -> sRGB curve -> JPEG (top row first, for glTF flipY=false)
import sys, numpy as np
from PIL import Image, ImageFilter
g = sys.argv[1]; size = int(sys.argv[2]) if len(sys.argv) > 2 else 2048
a = np.load(os.environ["UD"] + f"/lm_{g}.npy").astype(np.float32)
a = np.flipud(a)
v = np.clip(a / 4.0, 0, 1)
c = np.where(v <= 0.0031308, 12.92 * v, 1.055 * np.power(v, 1 / 2.4) - 0.055)
im = Image.fromarray((c * 255 + 0.5).astype(np.uint8), "RGB").filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
if size != im.size[0]: im = im.resize((size, size), Image.LANCZOS)
im.save(os.environ["UD"] + f"/site/lm_{g}.jpg", quality=88); print(g, "mean", float(a.mean()), "max", float(a.max()))
