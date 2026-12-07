"""GENERANDO UNA EXCEPCION ---GIOVANNI CHAVEZ FLORES---"""
def convertir_a_metros(texto):
    try:
        cm = float(texto)
    except ValueError:
        print("Dato inválido: escribe un número")
    else:
        print(cm / 100)

convertir_a_metros("250")
convertir_a_metros("dos")