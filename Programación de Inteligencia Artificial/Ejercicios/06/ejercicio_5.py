import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.metrics import confusion_matrix, roc_curve, auc, classification_report

sns.set_theme(style="whitegrid")

np.random.seed(42)
n = 600
datos_proyecto = pd.DataFrame({
    "feature_1": np.random.normal(0, 1, n),
    "feature_2": np.random.normal(0, 1, n),
    "feature_3": np.random.normal(0, 1, n),
    "target": np.random.choice([0, 1], n, p=[0.6, 0.4])
})
datos_proyecto["feature_1"] += datos_proyecto["target"] * 0.8
datos_proyecto["feature_2"] += datos_proyecto["target"] * 0.5
datos_proyecto["feature_3"] += np.random.normal(0, 0.3, n)

y_prob = np.where(datos_proyecto["target"] == 1,
                  np.clip(datos_proyecto["feature_1"] + datos_proyecto["feature_2"] * 0.5 + np.random.normal(0, 0.3, n), 0, 1),
                  np.clip(datos_proyecto["feature_1"] * 0.3 + np.random.normal(0, 0.3, n), 0, 1))

y_true = datos_proyecto["target"].values
y_pred = (y_prob >= 0.5).astype(int)          # umbral 0.5

# Métricas
cm = confusion_matrix(y_true, y_pred)
fpr, tpr, _ = roc_curve(y_true, y_prob)
roc_auc = auc(fpr, tpr)
print(classification_report(y_true, y_pred, digits=3))   # 3
print(f"AUC: {roc_auc:.3f}")

# 5. Figura con 4 subplots (incluye las tareas 1, 2 y 4)
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# 1. Scatter feature_1 vs feature_2 por target
sns.scatterplot(data=datos_proyecto, x="feature_1", y="feature_2",
                hue="target", alpha=0.6, ax=axes[0, 0])
axes[0, 0].set_title("feature_1 vs. feature_2")

# 2. Matriz de confusión
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=axes[0, 1],
            xticklabels=["Pred 0", "Pred 1"], yticklabels=["Real 0", "Real 1"])
axes[0, 1].set_title("Matriz de confusión (umbral 0.5)")

# 4. Curva ROC
axes[1, 0].plot(fpr, tpr, label=f"AUC = {roc_auc:.3f}")
axes[1, 0].plot([0, 1], [0, 1], "k--", label="Azar")
axes[1, 0].set_title("Curva ROC")
axes[1, 0].set_xlabel("FPR")
axes[1, 0].set_ylabel("TPR")
axes[1, 0].legend(loc="lower right")

# Distribución de probabilidades por clase real
sns.histplot(x=y_prob, hue=y_true, bins=30, element="step", ax=axes[1, 1])
axes[1, 1].axvline(0.5, color="red", linestyle="--", label="Umbral 0.5")
axes[1, 1].set_title("Distribución de probabilidades")
axes[1, 1].set_xlabel("Probabilidad predicha")

plt.tight_layout()
plt.show()