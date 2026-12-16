import pandas as pd

# Dataset simulado de pacientes
datos_pacientes = pd.DataFrame({
    "id": range(1, 11),
    "edad": [45, 52, 38, 61, 47, 55, 42, 58, 50, 44],
    "indice_tumor": [3.5, 5.2, 2.8, 6.1, 4.0, 5.5, 2.5, 5.8, 4.5, 3.0],
    "profundidad": [2.1, 4.5, 1.5, 5.0, 3.0, 4.8, 1.2, 4.9, 3.5, 2.0],
    "diagnostico": ["benigno", "maligno", "benigno", "maligno", "benigno",
                    "maligno", "benigno", "maligno", "maligno", "benigno"]
})

# Tareas:
# 1. Muestra las primeras 5 filas y un resumen estadístico.
print(datos_pacientes.head(5))
print(datos_pacientes.describe(include="all"))
# 2. Elimina la columna "id" (no es útil para el modelo).
datos_pacientes.drop(columns=["id"], inplace=True)
# 3. Codifica "diagnostico" como binario: benigno=0, maligno=1.
datos_pacientes["diagnostico"] = datos_pacientes["diagnostico"].map({"benigno": 0, "maligno": 1})
# 4. Extrae las características (X) y las etiquetas (y) como arrays NumPy.
X = datos_pacientes[["edad", "indice_tumor", "profundidad"]].to_numpy()
print("X", X)
y = datos_pacientes["diagnostico"].to_numpy()
# 5. Verifica que X es un array 2D y y es 1D.
print("X:", type(X), "| ndim =", X.ndim, "| shape =", X.shape)
print("y:", type(y), "| ndim =", y.ndim, "| shape =", y.shape)