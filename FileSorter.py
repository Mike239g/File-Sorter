import os, shutil

path = "C:/Users/miky_/Downloads/"

archivos = os.listdir(path)

carpetas = {'Pdf files' : '.pdf',
            'images' : '.png'}

archivos_a_mover = []

for carpeta, terminacion in carpetas.items():
    if not os.path.exists(path + carpeta):
        print("aun no existe carpeta para archivos: " + carpeta)
    for archivo in archivos:
        if terminacion in archivo:
            #print(archivo)
            ...