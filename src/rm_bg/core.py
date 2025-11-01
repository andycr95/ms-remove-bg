from io import BytesIO
from typing import Optional, Tuple
from PIL import Image, ImageCms, ImageFile, ExifTags
import numpy as np

# rembg backend
from rembg import remove

ImageFile.LOAD_TRUNCATED_IMAGES = True


def _preserve_exif(src_img: Image.Image, dst_img: Image.Image):
    try:
        exif = src_img.info.get('exif')
        if exif:
            dst_img.info['exif'] = exif
    except Exception:
        pass


def remove_background(
    input_path: str,
    output_path: str,
    keep_format: bool = False,
    bg_color: Optional[Tuple[int, int, int]] = None,
):
    """Remove background from an image file.

    - If keep_format is False: output PNG with alpha channel (preserves resolution and exif when possible).
    - If keep_format is True and bg_color is provided: composite onto bg_color and save in original format.

    Returns the output path on success.
    """
    # Open input image with Pillow
    with Image.open(input_path) as img:
        original_format = img.format
        size = img.size

        # Ensure RGBA input for rembg processing (rembg expects bytes)
        with BytesIO() as input_buf:
            # Convert to RGBA to preserve transparency if present
            img.convert('RGBA').save(input_buf, format='PNG')
            input_bytes = input_buf.getvalue()

        # Call rembg to remove background
        output_bytes = remove(input_bytes)

        # Load result as image
        with BytesIO(output_bytes) as out_buf:
            out_img = Image.open(out_buf).convert('RGBA')

        # Preserve size (rembg should keep it, but ensure)
        if out_img.size != size:
            out_img = out_img.resize(size, resample=Image.LANCZOS)

        # Preserve Exif
        _preserve_exif(img, out_img)

        # If keep_format and original format isn't PNG and bg_color provided, composite
        if keep_format and original_format and original_format.upper() != 'PNG' and bg_color is not None:
            # Create background image and composite
            bg = Image.new('RGB', out_img.size, color=bg_color)
            bg.paste(out_img, mask=out_img.split()[3])  # use alpha channel as mask
            # Save in original format
            bg.save(output_path, format=original_format)
        else:
            # Default: save as PNG with alpha
            out_img.save(output_path, format='PNG')

    return output_path
