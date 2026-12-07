from edades import validar_edad

valores_prueba = (0, 120, 121)

for edad in valores_prueba:
    try:
        resultado = validar_edad(edad)
        print(f"Edad {edad}: valor devuelto -> {resultado}")
    except ValueError as error:
        print(f"Edad {edad}: excepción lanzada -> {error}")