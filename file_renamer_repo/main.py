import os

def rename_files(folder, prefix="file", start=1):
    files = os.listdir(folder)
    counter = start

    for filename in files:
        ext = os.path.splitext(filename)[1]
        new_name = f"{prefix}_{counter}{ext}"
        old_path = os.path.join(folder, filename)
        new_path = os.path.join(folder, new_name)
        os.rename(old_path, new_path)
        print(f"Переименован: {filename} -> {new_name}")
        counter += 1

if __name__ == "__main__":
    target_folder = input("Введите путь к папке с файлами: ")
    rename_files(target_folder)
