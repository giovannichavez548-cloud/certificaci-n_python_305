"""Eliminar un borrado y avisar si el archivo no existe"""
import os #permite eliminar un archivo con os.remove()
try:
    #Buscar el archivo en la carpeta de trabajo e intentar eliminarlo
    os.remove("grupo_nuevo.txt")
except FileExistsError:
    # si python no encuentra el archivo muestra este aviso
    print("el archivo ya no existe")
