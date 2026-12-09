import pandas as pd
import numpy as np

# Datos de transacciones
transacciones = pd.DataFrame({
    "cliente": ["Ana", "Borja", "Ana", "Carmen", "Borja", "Ana", "Carmen", "David"],
    "monto": [100.0, 200.0, 150.0, 300.0, 250.0, 180.0, 280.0, 120.0],
    "categoria": ["Electrónica", "Ropa", "Electrónica", "Ropa", "Alimentación",
                  "Electrónica", "Ropa", "Alimentación"]
})

# 1. Gasto medio por cliente, como nueva columna
transacciones["gasto_medio_cliente"] = transacciones.groupby("cliente")["monto"].transform("mean")

# 2. Número de transacciones por cliente
transacciones["n_transacciones"] = transacciones.groupby("cliente")["monto"].transform("count")
print("Transacciones por cliente: " , transacciones)

# 3. Gasto total por categoría
gasto_categoria = transacciones.groupby("categoria")["monto"].sum()
print(gasto_categoria)

# 4. Característica: gasto medio por transacción de cada cliente
transacciones["gasto_total_cliente"] = transacciones.groupby("cliente")["monto"].transform("sum")
transacciones["gasto_medio_por_transaccion"] = (
    transacciones["gasto_total_cliente"] / transacciones["n_transacciones"]
)
print("Gasto medio por transaccion: ", transacciones["gasto_medio_por_transaccion"])

# 5. Clientes con gasto medio superior a la media global
media_global = transacciones["monto"].mean()                 
gasto_medio = transacciones.groupby("cliente")["monto"].mean()
print(gasto_medio[gasto_medio > media_global].index.tolist())