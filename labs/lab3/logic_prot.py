from PIL import Image

def discolor(image: Image.Image) -> Image.Image:
    pixels = image.load()
    width, height = image.size
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            par = int(r * 0.4 + g * 0.4 + b * 0.2)
            new_r = new_g = new_b = par
            pixels[x, y] = (new_r, new_g, new_b)
    return image
