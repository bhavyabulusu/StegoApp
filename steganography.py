def char_to_binary(c):
    return format(ord(c), '08b')

def binary_to_char(b):
    return chr(int(b, 2))

def hide_character(image, char, out_path="outputs/sky_stego.png"):
    pixels = list(image.getdata())
    binary = char_to_binary(char)

    new_pixels = []
    idx = 0

    for p in pixels:
        if idx < 8:
            p = (p & ~1) | int(binary[idx])
            idx += 1
        new_pixels.append(p)

    image.putdata(new_pixels)
    image.save(out_path)
    return image

def retrieve_character(image):
    pixels = list(image.getdata())
    binary = ""

    for i in range(8):
        binary += str(pixels[i] & 1)

    return binary_to_char(binary)