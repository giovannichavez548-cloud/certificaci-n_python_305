def suma(numero1, numero2): return numero1 + numero2
def resta(numero1, numero2): return numero1 - numero2
def multi(numero1, numero2): return numero1 * numero2
def divi(numero1, numero2): return numero1 / numero2

try:
    numero1 = float(input("Primer número: "))
    numero2 = float(input("Segundo número: "))

    print("Suma:", suma(numero1, numero2))
    print("Resta:", resta(numero1, numero2))
    print("Multiplicación:", multi(numero1, numero2))
    print("División:", divi(numero1, numero2))

except ValueError:
    print("solo ingresa números.")

except ZeroDivisionError:
    print("No se puede dividir entre cero.")

else:
    print("Operaciones realizadas.")

finally:
    print("Fin del programa.")


