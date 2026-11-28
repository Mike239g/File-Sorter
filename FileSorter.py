import os, shutil

path = "C:/Users/miky_/Downloads/"

archivos = os.listdir(path)

archivos = [f for f in archivos if os.path.isfile(path+'/'+f)]

carpetas = {'Pdf files' : ['.pdf'],
            'images' : ['.png', '.jpg', 'webp']}

if not os.path.exists(path + "otros/"):
        os.makedirs(path + "otros/")

# Generar carpetas
for carpeta, terminaciones in carpetas.items():
    # Generamos las carpetas si no existen
    if not os.path.exists(path + carpeta): 
        os.makedirs(path + carpeta)

# Clasificar archivos y mandarlos a sus carpetas
for archivo in archivos:
    archivo_tiene_carpeta = False

    for carpeta, terminaciones in carpetas.items():
        for terminacion in terminaciones:
            if archivo.endswith(terminacion):
                archivo_tiene_carpeta = True
                shutil.move(path + archivo, path + carpeta + "/" + archivo)
                break
    if not archivo_tiene_carpeta:
        shutil.move(path + archivo, path + "otros/" + archivo)