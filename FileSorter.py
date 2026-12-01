import os, shutil

carpetas = {'Pdf files' : ['.pdf'],
            'images' : ['.png', '.jpg', '.webp'],
            'Hojas de calculo' : ['.xlsx', '.csv']}


def Leer_Archivos(path: str):
    archivos = os.listdir(path)
    archivos = [
        f for f in archivos 
        if os.path.isfile(os.path.join(path,f))]
    return archivos


def Generar_Carpetas(path: str):

    os.makedirs(os.path.join(path, "otros"), exist_ok=True)

    for carpeta, terminaciones in carpetas.items():
        os.makedirs(os.path.join(path, carpeta), exist_ok=True)

def Organizar_Archivos(archivos: list, path: str):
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