import os, shutil

path = "C:/Users/miky_/Downloads/"

archivos = os.listdir(path)

archivos = [f for f in archivos if os.path.isfile(path+'/'+f)]

carpetas = {'Pdf files' : ['.pdf'],
            'images' : ['.png', '.jpg', 'webp']}

for carpeta, terminaciones in carpetas.items():
    # Generamos las carpetas si no existen
    if not os.path.exists(path + carpeta):
        os.makedirs(path + carpeta)
    
    # Revisamos si Cada archivo podría corresponder a alguna de las carpetas
    for archivo in archivos:
        for terminacion in terminaciones:
            if terminacion in archivo:
                shutil.move(path + archivo, path + carpeta + "/" + archivo)
                