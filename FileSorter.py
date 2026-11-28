import os, shutil

path = "C:/Users/miky_/Downloads/"

archivos = os.listdir(path)

carpetas = {'Pdf files' : '.pdf',
            'images' : '.png'}

archivos_a_mover = []

for carpeta, terminacion in carpetas.items():
    # Generamos las carpetas si no existen
    if not os.path.exists(path + carpeta):
        os.makedirs(path + carpeta)
    
    # Revisamos si Cada archivo podría corresponder a alguna de las carpetas
    for archivo in archivos:
        if terminacion in archivo:
            #print(archivo)
            shutil.move(path + archivo, path + carpeta + "/" + archivo)