import sys
if len(sys.argv) != 3:
    sys.exit("Uso: py practica2.py NUMERO1 NUMERO2")
numero1 = float(sys.argv[1])
numero2 = float(sys.argv[2])
suma = numero1 + numero2
print(f"La suma de {numero1} y {numero2} es {suma}")