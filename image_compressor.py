import os
from PIL import Image
import pillow_heif  # Import HEIC support

def compress_images(target_size_kb=80, max_width=1280, max_height=720):
    # Create a directory for compressed images if it doesn't exist
    output_folder = "compressed_images"
    os.makedirs(output_folder, exist_ok=True)

    # Supported image formats
    supported_formats = (".jpg", ".jpeg", ".png", ".heic")

    # Get list of image files in the current directory
    image_files = [file for file in os.listdir() if file.lower().endswith(supported_formats)]

    if not image_files:
        print("No images found in the current directory.")
        return

    for image_file in image_files:
        try:
            # Open HEIC files with pillow-heif
            if image_file.lower().endswith(".heic"):
                heif_file = pillow_heif.read_heif(image_file)
                img = Image.frombytes(
                    heif_file.mode, heif_file.size, heif_file.data
                )
            else:
                # Open other image formats with Pillow
                img = Image.open(image_file)

            # Convert PNG or HEIC to JPEG for better compression
            if img.format in ["PNG", "HEIC"]:
                img = img.convert("RGB")

            # Resize the image if necessary
            original_width, original_height = img.size
            if original_width > max_width or original_height > max_height:
                img.thumbnail((max_width, max_height))
                print(f"Resized {image_file} to {img.size}")

            # Set the initial quality and output path
            quality = 85
            output_path = os.path.join(output_folder, os.path.splitext(image_file)[0] + ".jpg")

            # Save the image iteratively until it's below the target size
            while True:
                img.save(output_path, "JPEG", optimize=True, quality=quality)

                # Check the file sizes
                file_size_kb = os.path.getsize(output_path) / 1024  # Convert to KB

                if file_size_kb <= target_size_kb or quality <= 10:  # Stop if below target or quality too low
                    break

                # Reduce quality and try again
                quality -= 5

            print(f"Compressed: {image_file} -> {output_path} ({file_size_kb:.2f} KB)")

        except Exception as e:
            print(f"Failed to compress {image_file}: {e}")

if __name__ == "__main__":
    # Set the desired target size and resizing dimensions
    compress_images(target_size_kb=70, max_width=1280, max_height=720)
