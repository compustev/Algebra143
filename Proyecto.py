import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime


def regresion_matricial(x, y):
    """Ecuaciones normales: beta = (A^T A)^-1 A^T y"""
    A = np.column_stack((np.ones(len(x)), x))   # matriz [1, x]
    AtA = A.T @ A
    Aty = A.T @ y
    beta = np.linalg.solve(AtA, Aty)
    return beta[0], beta[1], AtA, Aty


# 1. Datos de entrada
estudiante = input("Ingrese su nombre: ")
cantidad = int(input("Ingrese la cantidad de puntos que desea generar: "))
datos = int(input("¿Cuántos pares de datos desea ingresar?: "))

if datos < 2:
    raise ValueError("Necesitas al menos 2 pares de datos para calcular la regresión.")

X, Y = [], []
for i in range(datos):
    print(f"\nDato {i + 1}")
    X.append(float(input("Ingrese X: ")))
    Y.append(float(input("Ingrese Y: ")))

X = np.array(X)
Y = np.array(Y)

if np.all(X == X[0]):
    raise ValueError("Todos los X son iguales: la matriz no se puede invertir.")

# 2. Regresión con los datos ingresados (método matricial)
a, b, AtA, Aty = regresion_matricial(X, Y)

# 3. Desviación del ruido para los puntos generados
if datos > 2:
    sigma = np.std(Y - (a + b * X))
else:
    sigma = 0.8
sigma = max(sigma, 0.3)

# 4. Generar puntos: X = 1, 2, ..., cantidad  ->  Y = a + b*X + ruido
rng = np.random.default_rng()
X_nuevo = np.arange(1, cantidad + 1, dtype=float)
ruido = rng.normal(0, sigma * (1 + 0.05 * X_nuevo), cantidad)
Y_nuevo = a + b * X_nuevo + ruido

# 5. Reporte en consola
fecha = datetime.now().strftime("%d/%m/%Y")
print("\n" + "=" * 52)
print("            REPORTE DE REGRESIÓN LINEAL")
print("=" * 52)
print(f"Estudiante: {estudiante}")
print(f"Fecha: {fecha}")
print("-" * 52)
print("Método: ecuaciones normales  β = (AᵀA)⁻¹ · Aᵀ · Y")
print(f"AᵀA =\n{AtA}")
print(f"AᵀY = {Aty}")
print("-" * 52)
print("Fórmula: Y = a + bX")
print(f"  a (Intercepto) = {a:.4f}")
print(f"  b (Pendiente)  = {b:.4f}")
print(f"Ecuación final: Y = {a:.4f} + {b:.4f}X")
print("=" * 52)

# 6. Gráfica
tam_punto = float(np.clip(3000 / cantidad, 1, 40))
transparencia = float(np.clip(30 / cantidad ** 0.5, 0.05, 0.8))

fig, ax = plt.subplots(figsize=(10, 6))

ax.scatter(X_nuevo, Y_nuevo, color="blue", alpha=transparencia,
           s=tam_punto, edgecolors="none",
           label=f"Puntos generados ({cantidad})")

ax.plot(X_nuevo, a + b * X_nuevo, color="red", linewidth=2.5,
        label=f"Regresión: Y = {a:.2f} + {b:.2f}X")

ax.scatter(X, Y, color="green", s=60, zorder=3, label="Datos ingresados")

ax.set_xlim(1, max(cantidad, X.max()))
margen_y = 0.03 * (Y_nuevo.max() - Y_nuevo.min())
ax.set_ylim(Y_nuevo.min() - margen_y, Y_nuevo.max() + margen_y)

ax.set_title(f"Regresión Lineal ({estudiante}) - {cantidad} puntos")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.legend(loc="upper left", markerscale=3)
ax.grid(True, linestyle="--", alpha=0.5)
fig.tight_layout()
plt.show()