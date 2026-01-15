import sys

from PIL import Image
from PIL import ImageFilter

# images = []

# for arg in sys.argv[1:]:
#     img = Image.open(arg)
#     images.append(img)

# images[0].save(
#     "cats.gif", save_all=True, append_images=images[1], duration=200, loop=0
# )

def main():
    with Image.open("val2-2.webp") as img:
        print(img.size)
        print(img.format)
        img = img.rotate(180)
        img = img.filter(ImageFilter.FIND_EDGES)
        img.save("rotated-val.webp")

main()