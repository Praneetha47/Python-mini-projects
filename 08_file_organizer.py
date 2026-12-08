from pathlib import Path
import shutil

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif"},
    "Documents": {".pdf", ".docx", ".txt", ".csv"},
    "Archives": {".zip", ".tar", ".gz"},
}

def organize(folder_path):
    target = Path(folder_path)
    for file in target.iterdir():
        if file.is_file():
            for folder, exts in CATEGORIES.items():
                if file.suffix.lower() in exts:
                    dest = target / folder
                    dest.mkdir(exist_ok=True)
                    shutil.move(str(file), str(dest / file.name))
                    print(f"Moved {file.name} -> {folder}/")

if __name__ == "__main__":
    path = input("Enter folder path to organize (leave blank for current): ").strip() or "."
    organize(path)
