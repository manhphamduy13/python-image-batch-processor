from PIL import Image
import logging
import argparse
import os

logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")


class ImageProcessor:

    def __init__(self, image_path):
        logging.info("Processing...")
        self.image = None
        try:
            self.image = Image.open(image_path)
        except:
            logging.error("Error when opening image")

    def resize(self, width, height):
        if self.image is None:
            return
        logging.info("Resize...")
        self.image = self.image.resize((width, height))

    def grayscale(self):
        if self.image is None:
            return
        logging.info("Grayscaling...")
        self.image = self.image.convert("L")

    def rotate(self, degree):
        if self.image is None:
            return
        logging.info("Rotating...")
        self.image = self.image.rotate(degree)

    def crop(self, left, top, right, bottom):
        if self.image is None:
            return
        logging.info("Croping...")
        self.image = self.image.crop((left, top, right, bottom))

    def save(self, path):
        if self.image is None:
            return
        logging.info(f"Attempting to save to: {path}")
        if self.image is None:
            logging.error("No image to save (self.image is None)")
            return
        try:
            self.image.save(path)
        except:
            logging.error("Error when saving image")


def main():
    parser = argparse.ArgumentParser(
        description="Image Processing Program", epilog="Good luck"
    )

    parser.add_argument("--input", required=True, help="Folder storing images")
    parser.add_argument(
        "-w", "--width", type=int, help="Image Width you want to resize"
    )
    parser.add_argument("--height", type=int, help="Image Height you want to resize")
    parser.add_argument(
        "-c",
        "--crop",
        nargs=4,
        type=int,
        help="Size you want to crop (left,top,right,bottom)",
    )
    parser.add_argument("-d", "--degree", type=int, help="Degree you want to rotate")
    parser.add_argument("--gray", action="store_true")

    args = parser.parse_args()
    logging.info(f"Đang kiểm tra thư mục: {args.input}")
    all_images = os.listdir(args.input)
    for i in all_images:
        name = i.split(".")[0]
        full_path = os.path.join(args.input, i)
        new_path = os.path.join(args.input, "new_" + i)
        img = ImageProcessor(full_path)
        if img.image is None:
            continue
        if args.width and args.height:
            img.resize(args.width, args.height)
        if args.crop:
            crop_region = tuple(args.crop)
            img.crop(*crop_region)
        if args.gray:
            img.grayscale()
        if args.degree:
            img.rotate(args.degree)
        img.save(new_path)


if __name__ == "__main__":
    main()
