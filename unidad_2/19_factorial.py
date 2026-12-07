def factorial(Numero):
    if Numero <0:
        raise ValueError("el numero no debe ser negativo")
    elif Numero==0:
        return 1
    else:
        return Numero *factorial(Numero -1)
try:
  factorial(-3)
except ValueError as e:
    print("ocurrio un error")  

print(factorial(0))
print(factorial(1))
