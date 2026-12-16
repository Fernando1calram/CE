import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")

np.random.seed(42)
n = 500

datos_viviendas = pd.DataFrame({
    "metros": np.random.uniform(40, 200, n),
    "habitaciones": np.random.randint(1, 6, n),
    "antiguedad": np.random.uniform(0, 50, n),
    "planta": np.random.randint(0, 15, n),
    "garaje": np.random.choice([0, 1], n),
    "precio": 50000 + 300 * np.random.uniform(40, 200, n)
                 + 15000 * np.random.randint(1, 6, n)
                 - 1000 * np.random.uniform(0, 50, n)
                 + 5000 * np.random.randint(0, 15, n)
                 + 20000 * np.random.choice([0, 1], n)
                 + np.random.normal(0, 30000, n)
})

# 1. Pairplot
sns.pairplot(datos_viviendas, diag_kind="kde", plot_kws={"alpha": 0.5, "s": 15})
plt.suptitle("Pairplot de variables de viviendas", y=1.02)
plt.show()

# 2. Matriz de correlación y heatmap
corr = datos_viviendas.corr()
plt.figure(figsize=(7, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, square=True)
plt.title("Matriz de correlación")
plt.tight_layout()
plt.show()

# 3. Variable más correlacionada con el precio
corr_precio = corr["precio"].drop("precio").abs().sort_values(ascending=False)
print(corr_precio)
print("Más correlacionada:", corr_precio.index[0])

# 4. Gráfico de barras de correlaciones absolutas con "precio"
plt.figure(figsize=(7, 4))
sns.barplot(x=corr_precio.values, y=corr_precio.index, color="steelblue")
plt.title("Correlación absoluta con el precio")
plt.xlabel("|Correlación|")
plt.ylabel("Variable")
plt.tight_layout()
plt.show()