import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
epochs = np.arange(1, 101)
train_loss = 2.5 * np.exp(-epochs / 20) + np.abs(np.random.normal(0, 0.03, 100))
val_loss = 2.0 * np.exp(-epochs / 25) + np.abs(np.random.normal(0, 0.06, 100))

# 3. Epoch con el mínimo de val_loss
best_idx = np.argmin(val_loss)
best_epoch = epochs[best_idx]
best_val = val_loss[best_idx]
print(f"Mínimo de val_loss: {best_val:.4f} en el epoch {best_epoch}")

# 1 y 2. Gráfica
plt.figure(figsize=(9, 5))
plt.plot(epochs, train_loss, "-", label="Train loss")
plt.plot(epochs, val_loss, "--", label="Validation loss")

# 5. Línea vertical en el mejor epoch
plt.axvline(best_epoch, color="red", linestyle=":", label=f"Mejor val (epoch {best_epoch})")

plt.title("Curvas de pérdida: entrenamiento vs. validación")
plt.xlabel("Epoch")
plt.ylabel("Pérdida (loss)")
plt.legend()
plt.grid(True, alpha=0.3)
#plt.tight_layout()
plt.show()