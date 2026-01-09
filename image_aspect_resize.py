from torchvision.transforms import Resize, InterpolationMode


class ImageAspectResize:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "width": ("INT", {"default": 512, "min": 1, "display": "number"}),
                "height": ("INT", {"default": 512, "min": 1, "display": "number"}),
                "keep": (["width", "height"],),
                "interpolation": (["BICUBIC", "BILINEAR", "NEAREST", "NEAREST_EXACT"],),
                "antialias": (["on", "off"],),
            },
        }

    RETURN_TYPES = ("IMAGE", "INT", "INT")
    RETURN_NAMES = ("image", "width", "height")

    FUNCTION = "execute"

    #OUTPUT_NODE = False

    CATEGORY = "image/transform"

    _INTERPOLATION = {
        "BICUBIC": InterpolationMode.BICUBIC,
        "BILINEAR": InterpolationMode.BILINEAR,
        "NEAREST": InterpolationMode.NEAREST,
        "NEAREST_EXACT": InterpolationMode.NEAREST_EXACT,
    }

    def execute(self, image, width, height, keep, interpolation, antialias):
        [_, h, w, _] = image.shape
        aspect_ratio = w / h
        if keep == "width":
            height = int(width / aspect_ratio)
        else:
            width = int(height * aspect_ratio)
        resize = Resize((height, width), interpolation=self._INTERPOLATION[interpolation], antialias=(antialias == "on"))
        image = resize(image.permute(0, 3, 1, 2)).permute(0, 2, 3, 1)
        return image, width, height

    #@classmethod
    #def IS_CHANGED(s, image, string_field, int_field, float_field, print_to_screen):
    #    return ""


class DimensionResize:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "width": ("INT", {"default": 512, "min": 1, "display": "number"}),
                "height": ("INT", {"default": 512, "min": 1, "display": "number"}),
                "scale_width": ("FLOAT", {"default": 1.0, "step": 1.0, "round": 0.1, "display": "number"}),
                "scale_height": ("FLOAT", {"default": 1.0, "step": 1.0, "round": 0.1, "display": "number"}),
            },
        }

    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width", "height")

    FUNCTION = "execute"

    #OUTPUT_NODE = False

    CATEGORY = "image/transform"

    def execute(self, width, height, scale_width, scale_height):
        width = int(width * scale_width)
        height = int(height * scale_height)
        return width, height

    #@classmethod
    #def IS_CHANGED(s, image, string_field, int_field, float_field, print_to_screen):
    #    return ""
