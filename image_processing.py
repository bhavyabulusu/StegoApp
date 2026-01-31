from PIL import Image

def preprocess_image(image_path, out_path="outputs/sky_grayscale_128.png"):
    img = Image.open(image_path).convert("L")
    img = img.resize((128, 128))
    img.save(out_path)
    return img