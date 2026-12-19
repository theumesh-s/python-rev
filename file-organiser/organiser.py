
import os
import shutil

# os	Interact with the operating system, files, directories and paths
# shutil	Perform higher-level file operations such as copying and moving files

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Code": [".py", ".cpp", ".java", ".html"],
    "Data": [".csv", ".json", ".xlsx"],
    "Archives": [".zip", ".rar", ".7z"]
}


def validate_directory(path):
    return os.path.isdir(path)


def get_files(path):
    r"""
    os.listdir(path) - Returns the names of everything immediately inside the directory, including files and folders.
    
    full_path = os.path.join(path, filename) - 
    path = r"C:\Downloads"
    filename = "photo.jpg"
    C:\Downloads\photo.jpg
    
    We ignore sub-folders as os.path.isfile checks if its a file or not.
    """
    files = []

    for filename in os.listdir(path):
        full_path = os.path.join(path, filename)

        if os.path.isfile(full_path):
            files.append(filename)

    return files


def get_extension(filename):
    r'''
    os.path.splitext() - Splits a path into two parts: the root and the extension.
    os.path.splitext("photo.jpg")
    Returns a tuple:
    ('photo', '.jpg')
    Then we choose index 1 - '.jpg', We use .tolower() to help with edge cases like .JPG
    '''
    return os.path.splitext(filename)[1].lower()


def get_category(extension):
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def create_folder(path, category):
    r'''
    mkdir() vs makedirs() -
    mkdir() - Creates one folder
    makedirs() - Creates all necessary directories in the path.
    '''
    folder_path = os.path.join(path, category)

    os.makedirs(folder_path, exist_ok=True)

    return folder_path


def handle_duplicate(destination):
    name, extension = os.path.splitext(destination)
    counter = 1

    while os.path.lexists(destination):
        destination = f"{name}_{counter}{extension}"
        counter += 1

    return destination


def move_file(source, destination):
    destination = handle_duplicate(destination)

    shutil.move(source, destination)

    return destination


def preview_changes(path):
    files = get_files(path)
    changes = []

    for filename in files:
        extension = get_extension(filename)
        category = get_category(extension)

        changes.append((filename, category))

    return changes


def organise_files(path, changes):
    results = {
        "scanned": len(changes),
        "moved": 0,
        "folders_created": 0,
        "errors": []
    }

    for filename, category in changes:

        try:
            source = os.path.join(path, filename)
            folder = os.path.join(path, category)

            if not os.path.isdir(folder):
                create_folder(path, category)
                results["folders_created"] += 1

            destination = os.path.join(folder, filename)

            move_file(source, destination)

            results["moved"] += 1

        except OSError as error:
            results["errors"].append((filename, str(error)))

    return results


def generate_report(results):
    print("\n---------- SUMMARY ----------")

    print(f"Files scanned   : {results['scanned']}")
    print(f"Files moved     : {results['moved']}")
    print(f"Folders created : {results['folders_created']}")
    print(f"Errors          : {len(results['errors'])}")

    for filename, error in results["errors"]:
        print(f"{filename}: {error}")
