from os import path


PRESETS_PATH = path.join(path.dirname(path.realpath(__file__)), "resolutions.txt")


def load_image_presets():
    if path.isfile(PRESETS_PATH):
        with open(PRESETS_PATH) as f:
            print(f"Using image size presets from {PRESETS_PATH}")
            presets = {}
            for line in f:
                name, width, height = line.split(',')
                presets[name.strip()] = (int(width.strip()), int(height.strip()))
            return presets

    print(f"Cannot find image size presets config file {PRESETS_PATH}, using defaults")
    return {
        "512x512": (512, 512),
        "1024x1024": (1024, 1024),
    }


IMAGE_PRESETS = load_image_presets()

class ImageSizePresets:

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "preset": (list(IMAGE_PRESETS.keys()),),
            },
        }

    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width", "height")

    FUNCTION = "execute"

    #OUTPUT_NODE = False

    CATEGORY = "image"

    def execute(self, preset):
        return IMAGE_PRESETS[preset]

    #@classmethod
    #def IS_CHANGED(s, image, string_field, int_field, float_field, print_to_screen):
    #    return ""
