import pandas as pd
import numpy as np

clientes = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "nombre": ["Ana", "Borja", "Carmen", "David"],
    "region": ["Norte", "Sur", "Norte", "Este"]
})

# Fuente 2: Datos de compras
compras = pd.DataFrame({
    "cliente_id": [1, 1, 2, 3, 3, 3],
    "producto": ["Laptop", "Mouse", "Camiseta", "Libro", "Teléfono", "Tablet"],
    "precio": [1000.0, 25.0, 30.0, 15.0, 600.0, 350.0]
})

# 1. Fusionar clientes y compras por id / cliente_id
datos = pd.merge(clientes, compras, left_on="id", right_on="cliente_id", how="inner")
print(datos)

# 2. Gasto total por cliente
gasto_total = datos.groupby("nombre")["precio"].sum()
print(gasto_total)

# 3. Regiones con mayor gasto medio
gasto_region = datos.groupby("region")["precio"].mean().sort_values(ascending=False)
print(gasto_region)

# 4. Cliente sin compras (left join sobre clientes)
izq = pd.merge(clientes, compras, left_on="id", right_on="cliente_id", how="left")
sin_compras = izq[izq["cliente_id"].isnull()]["nombre"].tolist()
print(sin_compras)