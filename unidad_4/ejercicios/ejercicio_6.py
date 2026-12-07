"""CREAR UN ARCHIVO Y ABRIRLO ANTES DE ENTRAR AL TRY"""
archivo = open("registro.txt","w", encoding="uft-8")
try:
    archivo.write("inicio de la sesion \n")
finally:
    archivo.close
print(archivo.closed)    