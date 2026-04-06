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
# --- ESTO ES LO QUE HACE QUE EL PROGRAMA ARRANQUE ---
if __name__ == "__main__":
    print("--- CALCULADORA SIMPLE ---")
    operacion = input("¿Qué operación quieres hacer? (suma/resta/multiplicacion/division): ")
    n1 = float(input("Primer número: "))
    n2 = float(input("Segundo número: "))
    
    # Aquí es donde el programa usa las funciones que definiste arriba
    print(f"\nProcesando: {n1} {operacion} {n2}...")
    # (Aquí deberías llamar a tu función de cálculo que tengas programada)