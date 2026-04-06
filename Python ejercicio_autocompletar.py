import math
def es_primo(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limite = int(math.isqrt(n))  # raíz entera; en Python <3.8: int(math.sqrt(n))
    for d in range(3, limite + 1, 2):
        if n % d == 0:
            return False
    return True
    # Pruebas
for x in [1, 2, 17, 18, 97, 100]:
    print(x, "→", "primo" if es_primo(x) else "no primo")