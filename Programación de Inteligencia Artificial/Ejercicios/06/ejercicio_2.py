import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

sns.set_theme(style="whitegrid")

np.random.seed(42)
n = 300
datos_pacientes = pd.DataFrame({
    "edad": np.random.normal(55, 15, n),
    "presion_arterial": 80 + 0.5 * np.random.normal(55, 15, n) + np.random.normal(0, 10, n),
    "colesterol": np.random.exponential(200, n),
    "indice_masa_corporal": np.random.normal(27, 5, n),
    "riesgo_cardiovascular": np.random.choice(["Bajo", "Medio", "Alto"], n, p=[0.4, 0.35, 0.25])
})
datos_pacientes["presion_arterial"] = np.clip(datos_pacientes["presion_arterial"], 60, 200)
datos_pacientes["colesterol"] = np.clip(datos_pacientes["colesterol"], 50, None)

orden = ["Bajo", "Medio", "Alto"]
columnas_num = ["edad", "presion_arterial", "colesterol", "indice_masa_corporal"]

# 1. Pairplot de las variables numéricas
sns.pairplot(datos_pacientes[columnas_num], diag_kind="kde")
plt.suptitle("Pairplot de variables numéricas", y=1.02)
plt.show()

# 2. Heatmap de correlación
plt.figure(figsize=(7, 5))
sns.heatmap(datos_pacientes[columnas_num].corr(), annot=True, fmt=".2f",
            cmap="coolwarm", vmin=-1, vmax=1, square=True)
plt.title("Matriz de correlación")
plt.tight_layout()
plt.show()

# 3. Boxplot de colesterol por nivel de riesgo
plt.figure(figsize=(7, 5))
sns.boxplot(data=datos_pacientes, x="riesgo_cardiovascular", y="colesterol", order=orden)
plt.title("Colesterol por nivel de riesgo cardiovascular")
plt.xlabel("Riesgo cardiovascular")
plt.ylabel("Colesterol")
plt.tight_layout()
plt.show()

# 4. Scatter: presión arterial vs. IMC, coloreado por riesgo
plt.figure(figsize=(8, 5))
sns.scatterplot(data=datos_pacientes, x="indice_masa_corporal", y="presion_arterial",
                hue="riesgo_cardiovascular", hue_order=orden, alpha=0.7)
plt.title("Presión arterial vs. IMC según riesgo cardiovascular")
plt.xlabel("Índice de masa corporal")
plt.ylabel("Presión arterial")
plt.legend(title="Riesgo")
plt.tight_layout()
plt.show()