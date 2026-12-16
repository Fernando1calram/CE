import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, classification_report, roc_curve, auc

sns.set_theme(style="whitegrid")

np.random.seed(42)
n = 400
y_real = np.random.choice(["perro", "gato"], n, p=[0.5, 0.5])
y_pred = y_real.copy()
error_idx = np.random.choice(n, int(n * 0.15), replace=False)
for idx in error_idx:
    y_pred[idx] = "gato" if y_real[idx] == "perro" else "perro"

etiquetas = ["gato", "perro"]

# 1. Matriz de confusión
cm = confusion_matrix(y_real, y_pred, labels=etiquetas)
plt.figure(figsize=(5, 4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=etiquetas, yticklabels=etiquetas)
plt.title("Matriz de confusión")
plt.xlabel("Predicción")
plt.ylabel("Valor real")
plt.tight_layout()
plt.show()

# 2. Classification report
print(classification_report(y_real, y_pred, labels=etiquetas))

# 3. Curva ROC con probabilidades simuladas (clase positiva = "perro")
y_bin = (y_real == "perro").astype(int)
np.random.seed(7)
prob_perro = np.where(y_bin == 1,
                      np.random.beta(5, 2, n),   # perros: probabilidades altas
                      np.random.beta(2, 5, n))   # gatos: probabilidades bajas

fpr, tpr, _ = roc_curve(y_bin, prob_perro)
roc_auc = auc(fpr, tpr)

plt.figure(figsize=(6, 5))
plt.plot(fpr, tpr, label=f"ROC (AUC = {roc_auc:.3f})")
plt.plot([0, 1], [0, 1], "k--", label="Azar (AUC = 0.5)")
plt.title("Curva ROC")
plt.xlabel("Tasa de falsos positivos (FPR)")
plt.ylabel("Tasa de verdaderos positivos (TPR)")
plt.legend(loc="lower right")
plt.tight_layout()
plt.show()