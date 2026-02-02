# import os
# import subprocess

# input_folder = r"D:\15.06.2025\D\COLLEGE MEMORIES\Ninad\202601__"
# output_folder = r"C:\Munnar\Vids"

# os.makedirs(output_folder, exist_ok=True)

# for file_name in os.listdir(input_folder):
#     if not file_name.lower().endswith(".mov"):
#         continue

#     input_path = os.path.join(input_folder, file_name)
#     output_name = os.path.splitext(file_name)[0] + ".mp4"
#     output_path = os.path.join(output_folder, output_name)

#     command = [
#         "ffmpeg",
#         "-y",                     # overwrite if exists
#         "-i", input_path,
#         "-c:v", "libx264",        # video codec
#         "-preset", "slow",        # better compression
#         "-crf", "18",             # high quality (lower = better)
#         "-c:a", "aac",            # audio codec
#         "-b:a", "192k",
#         output_path
#     ]

#     subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

#     print(f"Converted: {file_name} → {output_name}")

# print("All MOV files converted to MP4")


import os
from PIL import Image
import pillow_heif

# Register HEIF opener with Pillow
pillow_heif.register_heif_opener()

# Input and output folders
input_folder = r"C:\Users\Admin\Desktop\post\Munnar"
output_folder = r"C:\Users\Admin\Desktop\post\New folder"

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

for file_name in os.listdir(input_folder):
    if file_name.lower().endswith(".heic"):
        input_path = os.path.join(input_folder, file_name)

        # Open HEIC image
        image = Image.open(input_path)

        # Convert filename to .jpg
        output_name = os.path.splitext(file_name)[0] + ".jpg"
        output_path = os.path.join(output_folder, output_name)

        # Save as JPG
        image.convert("RGB").save(output_path, "JPEG", quality=95)

        print(f"Converted: {file_name} → {output_name}")

print("✅ All HEIC images converted to JPG")