from .image_dim import ImageDim
from .image_aspect_presets import ImageAspectPresets
from .image_size_presets import ImageSizePresets
from .image_aspect_resize import ImageAspectResize, DimensionResize
from .inpaint import InpaintPrepare, InpaintRestore
from .prompt_customizer import NegativePromptCustomizer, PositivePromptCustomizer
from .fps_helper import FpsHelper

# Set the web directory, any .js file in that directory will be loaded by the frontend as a frontend extension
# WEB_DIRECTORY = "./somejs"

# A dictionary that contains all nodes you want to export with their names
# NOTE: names should be globally unique
NODE_CLASS_MAPPINGS = {
    "ImageDim": ImageDim,
    "ImageAspectPresets": ImageAspectPresets,
    "ImageSizePresets": ImageSizePresets,
    "ImageAspectResize": ImageAspectResize,
    "DimensionResize": DimensionResize,
    "NegativePromptCustomizer": NegativePromptCustomizer,
    "PositivePromptCustomizer": PositivePromptCustomizer,
    "InpaintPrepare": InpaintPrepare,
    "InpaintRestore": InpaintRestore,
    "FpsHelper": FpsHelper,
}

# A dictionary that contains the friendly/humanly readable titles for the nodes
NODE_DISPLAY_NAME_MAPPINGS = {
    "ImageDim": "Image Dimension",
    "ImageAspectPresets": "Image Aspect Presets",
    "ImageSizePresets": "Image Size Presets",
    "ImageAspectResize": "Aspect Resizing",
    "DimensionResize": "Dimension Resizing",
    "NegativePromptCustomizer": "Negative Prompt Customizer",
    "PositivePromptCustomizer": "Positive Prompt Customizer",
    "InpaintPrepare": "Inpaint Prepare",
    "InpaintRestore": "Inpaint Restore",
    "FpsHelper": "FPS Helper",
}
