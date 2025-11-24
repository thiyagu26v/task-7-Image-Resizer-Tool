import os
from PIL import Image

def resize_images(input_folder, output_folder, size=(800, 800), format="PNG"):
    # Create output folder if not exists
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for file_name in os.listdir(input_folder):
        try:
            file_path = os.path.join(input_folder, file_name)

            # Only process image files
            if file_name.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".bmp")):
                img = Image.open(file_path)

                # Resize image
                img = img.resize(size)

                # Remove extension & add PNG
                output_file = os.path.splitext(file_name)[0] + "." + format.lower()
                output_path = os.path.join(output_folder, output_file)

                # Save in required format
                img.save(output_path, format=format)
                print(f"Processed: {file_name} → {output_path}")

        except Exception as e:
            print(f"Error processing {file_name}: {e}")


# ---------- RUN ----------
input_folder = "input_images"
output_folder = "output_images"

resize_images(input_folder, output_folder, size=(800, 800), format="PNG")
