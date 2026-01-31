from PIL import Image, ImageDraw
import os

def generate_sky_image(path="outputs/sky_original.png"):
    img = Image.new("RGB", (256, 256))
    draw = ImageDraw.Draw(img)

    for y in range(256):
        r = 135
        g = 206 - y//3
        b = 235 - y//4
        draw.line([(0, y), (256, y)], fill=(r, g, b))

    img.save(path)
    return path