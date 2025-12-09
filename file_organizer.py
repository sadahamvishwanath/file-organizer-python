import os
import shutil

# File type categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Audio": [".mp3", ".wav", ".m4a"],
    "Archives": [".zip", ".rar", ".7z"],
}

def organize_files(folder_path):
    # If folder doesn't exist
    if not os.path.exists(folder_path):
        print("❌ Folder does not exist!")
        return
    
    print(f"\n📂 Organizing files in: {folder_path}\n")

    # Loop through items in folder
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        # Get file extension
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # Determine category
        category = None
        for folder, extensions in FILE_TYPES.items():
            if ext in extensions:
                category = folder
                break
        
        # If no category, put in "Others"
        if not category:
            category = "Others"

        # Create folder if not exists
        category_folder = os.path.join(folder_path, category)
        os.makedirs(category_folder, exist_ok=True)

        # Move file
        shutil.move(file_path, os.path.join(category_folder, filename))
        print(f"📁 Moved: {filename} → {category}/")

    print("\n✅ Organizing complete!")

def main():
    path = input("Enter folder path to organize: ")
    organize_files(path)

if __name__ == "__main__":
    main()
