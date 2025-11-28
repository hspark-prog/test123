import io
import base64
from PIL import Image, ImageEnhance
from typing import Tuple, Optional
import hashlib


class ImageProcessor:
    """Image preprocessing and utilities"""

    def __init__(self, target_size: Tuple[int, int] = (512, 512)):
        self.target_size = target_size

    def preprocess_image(self, image_bytes: bytes) -> Tuple[Image.Image, str]:
        """
        Preprocess uploaded image

        Args:
            image_bytes: Raw image bytes

        Returns:
            Tuple of (processed PIL Image, base64 encoded string)
        """
        # Open image
        image = Image.open(io.BytesIO(image_bytes))

        # Convert to RGB if necessary
        if image.mode != "RGB":
            image = image.convert("RGB")

        # Resize to target size
        image = self.resize_image(image, self.target_size)

        # Enhance brightness if needed
        image = self.auto_enhance(image)

        # Convert to base64 for VLM APIs
        base64_image = self.image_to_base64(image)

        return image, base64_image

    def resize_image(self, image: Image.Image, target_size: Tuple[int, int]) -> Image.Image:
        """
        Resize image while maintaining aspect ratio

        Args:
            image: PIL Image
            target_size: Target (width, height)

        Returns:
            Resized PIL Image
        """
        # Calculate aspect ratio
        img_ratio = image.width / image.height
        target_ratio = target_size[0] / target_size[1]

        if img_ratio > target_ratio:
            # Image is wider
            new_width = target_size[0]
            new_height = int(new_width / img_ratio)
        else:
            # Image is taller
            new_height = target_size[1]
            new_width = int(new_height * img_ratio)

        # Resize with high-quality resampling
        resized = image.resize((new_width, new_height), Image.Resampling.LANCZOS)

        # Create new image with target size and paste resized image centered
        final_image = Image.new("RGB", target_size, (255, 255, 255))
        paste_x = (target_size[0] - new_width) // 2
        paste_y = (target_size[1] - new_height) // 2
        final_image.paste(resized, (paste_x, paste_y))

        return final_image

    def auto_enhance(self, image: Image.Image) -> Image.Image:
        """
        Auto-enhance image brightness and contrast

        Args:
            image: PIL Image

        Returns:
            Enhanced PIL Image
        """
        # Enhance brightness slightly
        enhancer = ImageEnhance.Brightness(image)
        image = enhancer.enhance(1.1)

        # Enhance contrast slightly
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(1.1)

        return image

    def image_to_base64(self, image: Image.Image, format: str = "PNG") -> str:
        """
        Convert PIL Image to base64 string

        Args:
            image: PIL Image
            format: Image format (PNG, JPEG)

        Returns:
            Base64 encoded string
        """
        buffer = io.BytesIO()
        image.save(buffer, format=format)
        buffer.seek(0)
        return base64.b64encode(buffer.read()).decode("utf-8")

    def calculate_hash(self, image_bytes: bytes) -> str:
        """
        Calculate MD5 hash of image for caching

        Args:
            image_bytes: Raw image bytes

        Returns:
            MD5 hash string
        """
        return hashlib.md5(image_bytes).hexdigest()

    def validate_image(self, image_bytes: bytes, max_size: int = 5 * 1024 * 1024) -> bool:
        """
        Validate image size and format

        Args:
            image_bytes: Raw image bytes
            max_size: Maximum allowed size in bytes

        Returns:
            True if valid, False otherwise
        """
        # Check size
        if len(image_bytes) > max_size:
            return False

        try:
            # Try to open image
            image = Image.open(io.BytesIO(image_bytes))
            # Check format
            if image.format.lower() not in ["jpeg", "jpg", "png"]:
                return False
            return True
        except Exception:
            return False
