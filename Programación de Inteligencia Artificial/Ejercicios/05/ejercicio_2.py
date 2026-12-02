import pandas as pd

datos_caracteristicas = pd.DataFrame({
    "car_a": [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0],
    "car_b": [2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, 20.0],
    "car_c": [10.0, 8.0, 6.0, 4.0, 2.0, 1.0, 3.0, 5.0, 7.0, 9.0],
    "objetivo": [3.0, 5.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, 20.0, 22.0]
})

# 1. Matriz de correlación de todas las columnas
matriz_corr = datos_caracteristicas.corr()
print(matriz_corr.round(3))

# 2. Característica con mayor correlación con el objetivo
corr_objetivo = matriz_corr["objetivo"].drop("objetivo")
print("\nCorrelación con objetivo:\n", corr_objetivo.round(3))

# Por valor absoluto, ya que una correlación de -0.95 es tan informativa como +0.95
mejor = corr_objetivo.abs().idxmax()
print(f"\nMayor correlación (en valor absoluto): {mejor} ({corr_objetivo[mejor]:.3f})")

# 3. Comprobar redundancia entre car_a y car_b
r_ab = matriz_corr.loc["car_a", "car_b"]
print(f"\nCorrelación car_a vs car_b: {r_ab:.3f}")

if abs(r_ab) > 0.95:
    # Se elimina car_b y se conserva car_a (ver nota abajo sobre el criterio)
    datos_reducidos = datos_caracteristicas.drop(columns=["car_b"])
    print("Se elimina car_b por redundancia.")