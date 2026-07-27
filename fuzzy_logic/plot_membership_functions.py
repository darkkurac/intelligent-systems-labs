from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from fuzzy_braking import fuzzy_high, fuzzy_low, fuzzy_medium

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

# Скорость (0–120)
x_speed = np.linspace(0, 120, 200)
axes[0].plot(x_speed, [fuzzy_low(x, 0, 60) for x in x_speed], label="low")
axes[0].plot(x_speed, [fuzzy_medium(x, 30, 60, 90) for x in x_speed], label="medium")
axes[0].plot(x_speed, [fuzzy_high(x, 60, 120) for x in x_speed], label="high")
axes[0].set_title("Функции принадлежности: скорость")
axes[0].set_xlabel("Скорость (км/ч)")
axes[0].set_ylabel("Степень принадлежности")

# Расстояние (0–100)
x_distance = np.linspace(0, 100, 200)
axes[1].plot(x_distance, [fuzzy_low(x, 0, 40) for x in x_distance], label="near")
axes[1].plot(x_distance, [fuzzy_medium(x, 20, 50, 80) for x in x_distance], label="medium")
axes[1].plot(x_distance, [fuzzy_high(x, 60, 100) for x in x_distance], label="far")
axes[1].set_title("Функции принадлежности: расстояние")
axes[1].set_xlabel("Расстояние (м)")

# Торможение (0–100)
x_brake = np.linspace(0, 100, 200)
axes[2].plot(x_brake, [fuzzy_low(x, 0, 40) for x in x_brake], label="low")
axes[2].plot(x_brake, [fuzzy_medium(x, 20, 50, 80) for x in x_brake], label="medium")
axes[2].plot(x_brake, [fuzzy_high(x, 60, 100) for x in x_brake], label="high")
axes[2].set_title("Функции принадлежности: торможение")
axes[2].set_xlabel("Интенсивность (%)")

for axis in axes:
    axis.legend()
    axis.grid(alpha=0.3)

preview_path = Path(__file__).resolve().parents[1] / "preview" / "fuzzy-logic.png"
preview_path.parent.mkdir(exist_ok=True)
plt.tight_layout()
plt.savefig(preview_path, dpi=120)
