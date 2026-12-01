import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import BarycentricInterpolator, CubicSpline
# Función del ejercicio (x en radianes)
def f(x):
    return 100*np.sin(x) - 100*np.cos(x) + np.exp(-x/10)
# Intervalo asumido y punto de evaluación
a, b = 0.0, 1.0
x_eval = 0.75
# 1) Lagrange con 5 puntos equiespaciados
x5 = np.linspace(a, b, 5)
y5 = f(x5)
P5 = BarycentricInterpolator(x5, y5)
y_L5 = P5(x_eval)
# 2) Lagrange con 30 puntos equiespaciados
x30 = np.linspace(a, b, 30)
y30 = f(x30)
P30 = BarycentricInterpolator(x30, y30)
y_L30 = P30(x_eval)
# 3) Spline cúbico natural en 29 tramos iguales
S = CubicSpline(x30, y30, bc_type="natural")
y_S = S(x_eval)
# Valor exacto y errores
exacto = f(x_eval)
print("Exacto:       ", exacto)
print("Lagrange 5:   ", y_L5, " error =", abs(y_L5-exacto))
print("Lagrange 30:  ", y_L30, " error =", abs(y_L30-exacto))
print("Spline cúbico:", y_S, " error =", abs(y_S-exacto))
# 4) Gráfica conjunta
xx = np.linspace(a, b, 1000)
plt.plot(xx, f(xx), "k", lw=2.4, label="Función exacta")
plt.plot(xx, P5(xx), "--", label="Lagrange, 5 puntos")
plt.plot(xx, P30(xx), ":", lw=2.2, label="Lagrange, 30 puntos")
plt.plot(xx, S(xx), "-.", label="Spline cúbico natural, 30 puntos")
plt.scatter(x5, y5, label="Soporte de 5 puntos")
plt.axvline(x_eval, color="gray", alpha=0.55)
plt.scatter([x_eval], [exacto], color="black", zorder=5)
plt.xlabel("x (radianes)")
plt.ylabel("y")
plt.title("Comparación conjunta de las aproximaciones en [0,1]")
plt.grid(alpha=0.25)
plt.legend()
plt.tight_layout()
plt.show()
