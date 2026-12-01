import FileSorter as Sorter
import GUI

def main():
    path = "C:/Users/miky_/Downloads/"

    archivos = Sorter.Leer_Archivos(path)
    Sorter.Generar_Carpetas(path)
    Sorter.Organizar_Archivos(archivos, path)

if __name__ == "__main__":
    main()