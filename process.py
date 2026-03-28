import os
import subprocess

input_folder = "videos"
output_folder = "audios"

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

files = os.listdir(input_folder)

# Sort files alphabetically (so numbering is consistent)
files.sort()

for i, file in enumerate(files, start=1):
    # Remove file extension
    name_without_ext = os.path.splitext(file)[0]

    # Make a clean version of file name (optional)
    file_name = name_without_ext.replace(" ｜ ", " ").replace(" ", "_")

    # Sequential tutorial number
    tutorial_number = str(i)

    print(f"Processing {tutorial_number}: {file_name}")

    # Run ffmpeg to extract audio
    subprocess.run([
        "ffmpeg",
        "-i", os.path.join(input_folder, file),
        os.path.join(output_folder, f"{tutorial_number}_{file_name}.mp3")
    ])
