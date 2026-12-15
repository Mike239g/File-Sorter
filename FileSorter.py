import json
import os
import shutil

DEFAULT_FOLDERS = {
    'Pdf files': ['.pdf'],
    'images': ['.png', '.jpg', '.webp'],
    'Hojas de calculo': ['.xlsx', '.csv'],
}
CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "categories.json")


def Load_Categories():
    if not os.path.exists(CONFIG_PATH):
        return {folder: extensions.copy() for folder, extensions in DEFAULT_FOLDERS.items()}

    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as config_file:
            categories = json.load(config_file)
        if not isinstance(categories, dict) or not all(
            isinstance(folder, str)
            and isinstance(extensions, list)
            and all(isinstance(extension, str) for extension in extensions)
            for folder, extensions in categories.items()
        ):
            raise ValueError("The categories file has an invalid format.")
        return categories
    except (OSError, json.JSONDecodeError, ValueError):
        return {folder: extensions.copy() for folder, extensions in DEFAULT_FOLDERS.items()}


carpetas = Load_Categories()


def Save_Categories():
    temporary_path = CONFIG_PATH + ".tmp"
    with open(temporary_path, "w", encoding="utf-8") as config_file:
        json.dump(carpetas, config_file, ensure_ascii=False, indent=2)
        config_file.write("\n")
    os.replace(temporary_path, CONFIG_PATH)


def Leer_Archivos(path: str):
    archivos = os.listdir(path)
    archivos = [
        f for f in archivos 
        if os.path.isfile(os.path.join(path,f))]
    return archivos


def Generate_Folders(path: str):

    os.makedirs(os.path.join(path, "otros"), exist_ok=True)

    for carpeta, terminaciones in carpetas.items():
        os.makedirs(os.path.join(path, carpeta), exist_ok=True)

def Sort_Files(archivos: list, path: str):
    # Clasificar archivos y mandarlos a sus carpetas
    for archivo in archivos:
        archivo_tiene_carpeta = False

        for carpeta, terminaciones in carpetas.items():
            for terminacion in terminaciones:
                if archivo.lower().endswith(terminacion):
                    archivo_tiene_carpeta = True
                    shutil.move(os.path.join(path, archivo),os.path.join(path, carpeta, archivo))
                    break
        if not archivo_tiene_carpeta:
            shutil.move(
                os.path.join(path, archivo),
                os.path.join(path, "otros", archivo)
            )
