# Calcular el factorial de un número dado
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

# Solicitar al usuario un número para calcular su factorial
numero = int(input("Ingrese un número para calcular su factorial: "))

# Calcular el factorial del número ingresado
resultado = factorial(numero)

# Mostrar el resultado
print(f"El factorial de {numero} es {resultado}")


def suma_lista(lista):
    total = 0
    for elemento in lista:
        total += elemento
    return total

# Solicitar al usuario una lista de números
lista = list(map(int, input("Ingrese una lista de números separados por espacios: ").split()))

# Calcular la suma de la lista
resultado = suma_lista(lista)

# Mostrar el resultado
print(f"La suma de la lista es {resultado}")



