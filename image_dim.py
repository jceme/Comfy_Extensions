class ImageDim:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
            },
        }

    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width", "height")

    FUNCTION = "execute"

    #OUTPUT_NODE = False

    CATEGORY = "image"

    def execute(self, image):
        [_, height, width, _] = image.shape
        return width, height

    #@classmethod
    #def IS_CHANGED(s, image, string_field, int_field, float_field, print_to_screen):
    #    return ""
