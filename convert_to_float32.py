import torch

class ConvertToFloat32:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "convert"
    CATEGORY = "utils"

    def convert(self, image):
        return (image.to(dtype=torch.float32),)
NODE_CLASS_MAPPINGS = {
    "ConvertToFloat32": ConvertToFloat32
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ConvertToFloat32": "Convert Image to Float32"
}