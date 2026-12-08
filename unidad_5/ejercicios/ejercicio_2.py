"""organizador de archivos"""
import os

carpeta = "laboratotios_os"
print("directorio de trabajo", os.getcwd())
os.makedirs(carpeta, exist_ok=True)

origen = os.path.join(carpeta, "borrador.txt")
destino = os.path.join(carpeta, "reporte.txt")
with open(origen, "w", encoding="utf-8") as archivo:
    archivo.write("inventario de practicas")

os.replace(origen, destino)
print(sorted(os.listdir(carpeta)))