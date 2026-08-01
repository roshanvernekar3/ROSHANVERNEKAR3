from PIL import Image

# Light -> Dark
ASCII_RAMP = " .`^,:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"


class ASCIIConverter:
    def __init__(self, width=100):
        self.width = width

    def load_image(self, image_path):
        """Load image and convert to grayscale."""
        image = Image.open(image_path).convert("L")
        return image

    def resize_image(self, image):
        """Resize while maintaining aspect ratio."""
        aspect_ratio = image.height / image.width
        height = int(self.width * aspect_ratio * 0.55)
        return image.resize((self.width, height))

    def pixel_to_ascii(self, pixel):
        """Convert one grayscale pixel to one ASCII character."""
        index = pixel * (len(ASCII_RAMP) - 1) // 255
        return ASCII_RAMP[index]

    def convert(self, image_path):
        """Return ASCII art as a list of strings."""
        image = self.load_image(image_path)
        image = self.resize_image(image)

        pixels = list(image.getdata())

        ascii_rows = []

        for y in range(image.height):
            row = ""

            for x in range(image.width):
                pixel = pixels[y * image.width + x]
                row += self.pixel_to_ascii(pixel)

            ascii_rows.append(row)

        return ascii_rows