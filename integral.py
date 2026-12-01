import math

# Función
def f(x):
    return math.sin(x)

# Extremos
a = 0
b = 1

# Regla del punto medio
punto_medio = (b - a) * f((a + b) / 2)

# Regla del trapecio
trapecio = (b - a) / 2 * (f(a) + f(b))

# Valor exacto
exacto = 1 - math.cos(1)

# Errores absolutos
error_medio = abs(exacto - punto_medio)
error_trapecio = abs(exacto - trapecio)

print("Punto medio:", punto_medio)
print("Trapecio:", trapecio)
print("Valor exacto:", exacto)
print("Error del punto medio:", error_medio)
print("Error del trapecio:", error_trapecio)