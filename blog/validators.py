from django.core.exceptions import ValidationError
from django.core.files.images import get_image_dimensions

def validate_image_size(image):
    max_size = 5 * 1024 * 1024

    if image.size > max_size:
        raise ValidationError(
            "Image size must not exceed 5 MB."
        )
def validate_dimensions(image, max_width, max_height):
    width, height = get_image_dimensions(image)

    if width is None or height is None:
        raise ValidationError("Invalid image.")

    if width > max_width or height > max_height:
        raise ValidationError(
            f"Image dimensions must not exceed "
            f"{max_width}x{max_height} pixels."
        )


def validate_image_dimensions_post(image):
    validate_dimensions(image, 3000, 3000)


def validate_image_dimensions_comment(image):
    validate_dimensions(image, 200, 200)

def validate_image_dimensions(image):
    validate_dimensions(image, 3000, 3000)    