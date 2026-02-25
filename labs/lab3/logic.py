from PIL import Image


def is_valid(binary_string: str, width: int, height: int) -> bool:
    return len(binary_string) <= width * height * 3


def encode(image: Image.Image, string: str) -> (bool, Image.Image):
    pixels = image.load()
    binary_string = "".join(bin(ord(char))[2:].zfill(8) for char in string) + "00000000"
    width, height = image.size
    flag = True
    if not is_valid(binary_string, width, height):
        flag = False
    if flag:
        x, y = 0, 0
        for i in range(2, len(binary_string), 3):
            r, g, b = pixels[x, y]
            new_r = (r & 0xFE) | int(binary_string[i - 2], 2)
            new_g = (g & 0xFE) | int(binary_string[i - 1], 2)
            new_b = (b & 0xFE) | int(binary_string[i], 2)
            pixels[x, y] = (new_r, new_g, new_b)
            x += 1
            if x == width:
                y += 1
                x = 0
    return flag, image


def decode(image: Image.Image) -> str:
    pixels = image.load()
    width, height = image.size
    string = ""
    symbol = ""
    for y in range(height):
        for x in range(width):
            for color_channel in pixels[x, y]:
                symbol += str(color_channel & 1)
                if len(symbol) == 8:
                    if symbol == "00000000":
                        return string
                    string += chr(int(symbol, 2))
                    symbol = ""
    return string
