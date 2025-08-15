import os
import shutil

# Paths 
source_folder = r"C:\Users\pravi\OneDrive\Pictures"
destination_folder = r"C:\Users\pravi\Pictures\JPG_Files"

# Create the destination folder if it doesn't exist
os.makedirs(destination_folder, exist_ok=True)

# Loop through all files in the source folder
for filename in os.listdir(source_folder):
    if filename.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)
        
        # Move the file
        shutil.move(source_path, destination_path)
        print(f"Moved: {filename}")

print(" All .jpg files have been moved successfully!")

