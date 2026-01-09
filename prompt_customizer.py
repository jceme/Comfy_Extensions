PREFIX = True

class CustomizerBase:

    @classmethod
    def INPUT_TYPES_BASE(cls, customizations):
        return {
            "optional": {
                "prompt": ("STRING", {
                    "multiline": True,
                    "default": "",
                }),
                **{name: ("FLOAT", {
                    "default": default_value,
                    "min": 0.0,
                    "max": 1.0,
                    "step": 0.1,
                    "round": 0.001,
                    "display": "number",
                }) for name, (_, default_value, *_) in customizations.items()},
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("Prompt",)

    FUNCTION = "execute"

    CATEGORY = "conditioning"

    @staticmethod
    def _fmt_customization(values, customizations, prefix):
        for name, strength in values.items():
            if strength > 0.0:
                text, _, *opts = customizations[name]
                is_prefix = len(opts) > 0 and opts[0]
                if is_prefix == prefix:
                    yield f"({text}:{strength})"

    def execute_with_customizations(self, prompt, customizations, **kwargs):
        prefix = ", ".join(self._fmt_customization(kwargs, customizations, prefix=True)).strip()
        suffix = ", ".join(self._fmt_customization(kwargs, customizations, prefix=False)).strip()
        prompt = prompt.strip()
        text = ", ".join(filter(None, (prefix, prompt, suffix)))
        return (text,)


NEGATIVE_CUSTOMIZATIONS = {
    "label": ("text, label, signature, watermark", 1.0),
    "lowres": ("lowres, worst quality, low quality, jpeg artifacts", 1.0),
    "mutilated": ("ugly, morbid, mutilated, mutation, deformed, dehydrated, bad anatomy, bad proportions, disfigured, gross proportions", 1.0),
    "cropped": ("cropped, out of frame", 1.0),
    "mutated_face": ("poorly drawn face, cloned face, long neck", 1.0),
    "mutated_hands": ("extra fingers, mutated hands, poorly drawn hands, missing arms, extra arms, fused fingers, too many fingers", 1.0),
    "mutated_limbs": ("extra limbs, malformed limbs, missing legs, extra legs", 1.0),
    "no_colors": ("monochrome, grayscale", 1.0),
    "errorous": ("error, duplicate", 1.0),
    "blurry": ("blurry", 1.0),
}


class NegativePromptCustomizer(CustomizerBase):

    @classmethod
    def INPUT_TYPES(cls):
        return cls.INPUT_TYPES_BASE(NEGATIVE_CUSTOMIZATIONS)

    def execute(self, prompt, **kwargs):
        return self.execute_with_customizations(prompt, NEGATIVE_CUSTOMIZATIONS, **kwargs)


POSITIVE_CUSTOMIZATIONS = {
    "photo": ("raw photo", 1.0, PREFIX),
    "high_quality": ("8k uhd, absurdres, high quality", 1.0),
    "detailed": ("intricate, max detail, highly detailed", 0.0),
    "camera": ("dslr, Fujifilm XT3", 0.0),
    "full_body": ("full body, visible feet", 0.0),
    "detailed_skin": ("highly detailed skin", 1.0),
    "raytraced": ("raytracing, photorealistic, octane render, blender cycles", 0.0),
}


class PositivePromptCustomizer(CustomizerBase):

    @classmethod
    def INPUT_TYPES(cls):
        return cls.INPUT_TYPES_BASE(POSITIVE_CUSTOMIZATIONS)

    def execute(self, prompt, **kwargs):
        return self.execute_with_customizations(prompt, POSITIVE_CUSTOMIZATIONS, **kwargs)
