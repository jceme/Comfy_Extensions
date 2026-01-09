import torch
from torchvision.transforms import Resize, InterpolationMode

_INTERPOLATION = {
    "BICUBIC": InterpolationMode.BICUBIC,
    "BILINEAR": InterpolationMode.BILINEAR,
    "NEAREST": InterpolationMode.NEAREST,
    "NEAREST_EXACT": InterpolationMode.NEAREST_EXACT,
}


class InpaintPrepare:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "mask": ("MASK",),
                "margin": ("INT", {"default": 10, "min": 0, "display": "number"}),
                "width": ("INT", {"default": 512, "min": 1, "display": "number"}),
                "height": ("INT", {"default": 512, "min": 1, "display": "number"}),
                "interpolation": (["BICUBIC", "BILINEAR", "NEAREST", "NEAREST_EXACT"],),
                "antialias": (["on", "off"],),
            },
        }

    RETURN_TYPES = ("IMAGE", "MASK", "INPAINT_DATA")
    RETURN_NAMES = ("image", "mask", "inpaint_data")

    FUNCTION = "execute"

    #OUTPUT_NODE = False

    CATEGORY = "inpaint"

    @staticmethod
    def get_mask_bounding_box(mask):
        mask = mask[0]
        # Get the indices of non-zero elements
        non_zero_indices = torch.nonzero(mask)

        # Calculate the minimum and maximum of these indices to get the bounding box
        y_min, x_min = torch.min(non_zero_indices, dim=0).values
        y_max, x_max = torch.max(non_zero_indices, dim=0).values

        return x_min.item(), y_min.item(), x_max.item(), y_max.item()

    def execute(self, image, mask, margin, width, height, interpolation, antialias):
        """
        Prepare image and mask for inpainting

        :param image: Torch tensor of shape (batch, height, width, channels)
        :param mask: Torch tensor of shape (batch, height, width), floats in [0, 1]
        :param margin: Margin size around the mask
        :param width: Target image width
        :param height: Target image height
        :param interpolation: Interpolation mode for resizing
        :param antialias: Whether to use antialiasing for resizing
        """
        orig_image = image.clone()
        [_, h, w, _] = image.shape

        x_min, y_min, x_max, y_max = self.get_mask_bounding_box(mask)

        # Expand the bounding box by the margin
        x_min = max(0, x_min - margin)
        y_min = max(0, y_min - margin)
        x_max = min(w, x_max + margin)
        y_max = min(h, y_max + margin)

        # Crop the image and mask to the expanded bounding box
        image = image[:, y_min:y_max, x_min:x_max, :]
        mask = mask[:, y_min:y_max, x_min:x_max]

        # Calc resize dimensions respecting aspect ratio
        aspect_ratio = (x_max - x_min) / (y_max - y_min)
        if width / height > aspect_ratio:
            width = int(height * aspect_ratio)
        else:
            height = int(width / aspect_ratio)

        resize = Resize((height, width), interpolation=_INTERPOLATION[interpolation], antialias=(antialias == "on"))
        image = resize(image.permute(0, 3, 1, 2)).permute(0, 2, 3, 1)
        mask = resize(mask.unsqueeze(1)).squeeze(1)

        return image, mask, (orig_image, x_min, y_min, x_max, y_max)

    #@classmethod
    #def IS_CHANGED(s, image, string_field, int_field, float_field, print_to_screen):
    #    return ""


class InpaintRestore:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "inpaint_image": ("IMAGE",),
                "inpaint_data": ("INPAINT_DATA",),
                "interpolation": (["BICUBIC", "BILINEAR", "NEAREST", "NEAREST_EXACT"],),
                "antialias": (["on", "off"],),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)

    FUNCTION = "execute"

    #OUTPUT_NODE = False

    CATEGORY = "inpaint"

    def execute(self, inpaint_image, inpaint_data, interpolation, antialias):
        """
        Restores the inpaint by integrating the inpainted image back into the original image

        :param inpaint_image: Torch tensor of shape (batch, height, width, channels)
        :param inpaint_data: Additional inpaint data
        :param interpolation: Interpolation mode for resizing
        :param antialias: Whether to use antialiasing for resizing
        """
        orig_image, x_min, y_min, x_max, y_max = inpaint_data

        # Resize inpaint image to original cropped size from inpaint data
        resize = Resize((y_max - y_min, x_max - x_min), interpolation=_INTERPOLATION[interpolation], antialias=(antialias == "on"))
        inpaint_image = resize(inpaint_image.permute(0, 3, 1, 2)).permute(0, 2, 3, 1)

        # Reintegrate inpaint image back into original image
        image = orig_image.clone()
        image[:, y_min:y_max, x_min:x_max, :] = inpaint_image

        return image,

    #@classmethod
    #def IS_CHANGED(s, image, string_field, int_field, float_field, print_to_screen):
    #    return ""
