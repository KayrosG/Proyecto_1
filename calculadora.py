"""
Calculadora por consola: opera hasta que el usuario escribe 'salir'.
"""

from operator import add, mul, sub


def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")
    return a / b


# Diccionario: nombre de operación -> función (a, b) -> resultado
OPERACIONES = {
    "suma": add,
    "resta": sub,
    "multiplicacion": mul,
    "multiplicación": mul,
    "division": dividir,
    "división": dividir,
}


def normalizar_operacion(texto: str) -> str:
    """Unifica mayúsculas y variantes con/sin tilde."""
    t = texto.strip().lower()
    return {
        "multiplicación": "multiplicacion",
        "división": "division",
    }.get(t, t)


def pedir_numero(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje).strip().replace(",", "."))
        except ValueError:
            print("Entrada no válida. Escribe un número (ej: 3 o 2.5).")


def main() -> None:
    print("Calculadora — operaciones: suma, resta, multiplicacion, division")
    print('Escribe "salir" como operación para terminar.\n')

    while True:
        op_raw = input("Operación: ").strip()
        if not op_raw:
            continue

        operacion = normalizar_operacion(op_raw)
        if operacion == "salir":
            print("¡Hasta luego!")
            break

        if operacion not in OPERACIONES:
            print(
                "Operación no reconocida. Usa: suma, resta, multiplicacion o division.\n"
            )
            continue

        a = pedir_numero("Primer número: ")
        b = pedir_numero("Segundo número: ")

        funcion = OPERACIONES[operacion]
        try:
            resultado = funcion(a, b)
        except ZeroDivisionError as e:
            print(f"Error: {e}\n")
            continue

        print(f"Resultado: {resultado}\n")


if __name__ == "__main__":
    main()
