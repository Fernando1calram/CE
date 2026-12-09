import pandas as pd
import numpy as np

# Dataset simulado de ventas con valores faltantes
ventas = pd.DataFrame({
    "tienda": ["A", "A", "B", "B", "C", "C", "D", "D"],
    "mes": [1, 2, 1, 2, 1, 2, 1, 2],
    "ventas": [100.0, np.nan, 200.0, 180.0, np.nan, np.nan, 150.0, 160.0],
    "inversion_mkt": [50.0, 55.0, 80.0, 75.0, 60.0, np.nan, 45.0, 48.0],
    "dia_semana": ["Lunes", "Martes", "Lunes", "Martes", "Lunes", "Martes", "Lunes", "Martes"]
})

# 1. Valores faltantes por columna
print(ventas.isnull().sum())

# 2. Rellenar "ventas" con la media de cada tienda
ventas["ventas"] = ventas["ventas"].fillna(
    ventas.groupby("tienda")["ventas"].transform("mean")
)
# La tienda C tiene los dos valores a NaN, así que su media también es NaN.
# Para esos casos usamos la media global como respaldo:
ventas["ventas"] = ventas["ventas"].fillna(ventas["ventas"].mean())

# 3. Rellenar "inversion_mkt" con la media global
ventas["inversion_mkt"] = ventas["inversion_mkt"].fillna(ventas["inversion_mkt"].mean())

# 4. Codificar "dia_semana" con get_dummies
ventas = pd.get_dummies(ventas, columns=["dia_semana"], dtype=int)

# 5. Extraer X (características) e y (ventas) como arrays NumPy
X = ventas.drop(columns=["ventas", "tienda"]).values
y = ventas["ventas"].values

print(X.shape, y.shape)   # (8, 4) (8,)