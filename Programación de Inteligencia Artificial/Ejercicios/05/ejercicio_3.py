# Dataset simulado de ventas con valores faltantes
ventas = pd.DataFrame({
    "tienda": ["A", "A", "B", "B", "C", "C", "D", "D"],
    "mes": [1, 2, 1, 2, 1, 2, 1, 2],
    "ventas": [100.0, np.nan, 200.0, 180.0, np.nan, np.nan, 150.0, 160.0],
    "inversion_mkt": [50.0, 55.0, 80.0, 75.0, 60.0, np.nan, 45.0, 48.0],
    "dia_semana": ["Lunes", "Martes", "Lunes", "Martes", "Lunes", "Martes", "Lunes", "Martes"]
})

# Tareas:
# 1. Identifica cuántos valores faltantes hay en cada columna.
# 2. Rellena los valores faltantes de "ventas" con la media de cada tienda.
# 3. Rellena los valores faltantes de "inversion_mkt" con la media global.
# 4. Codifica "dia_semana" como numérico usando `pd.get_dummies()`.
# 5. Extrae X (características) e y (ventas) como arrays NumPy para un modelo de regresión.

# Tu solución aquí