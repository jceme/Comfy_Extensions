class ImageAspectPresets:

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "aspect_width": ("INT", {"default": 1, "min": 1, "display": "number"}),
                "aspect_height": ("INT", {"default": 1, "min": 1, "display": "number"}),
                "max_size": ("INT", {"default": 1024, "min": 1, "display": "number"}),
            },
        }

    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width", "height")

    FUNCTION = "execute"

    #OUTPUT_NODE = False

    CATEGORY = "image"

    def execute(self, aspect_width, aspect_height, max_size):
        ratio = aspect_width / aspect_height

        if ratio >= 1:
            width = max_size
            height = round(max_size / ratio)
        else:
            height = max_size
            width = round(max_size * ratio)

        return width, height

        #@classmethod
        #def IS_CHANGED(s, image, string_field, int_field, float_field, print_to_screen):
        #    return ""
