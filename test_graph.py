from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Тестовые данные: годы и ВВП на душу населения
data = {
    "Year": [1990, 2000, 2010, 2020, 2023],
    "gdp_per_capita": [5000, 7000, 9000, 12000, 15000],
}
by_year = pd.DataFrame(data)

# Создаём папку output, если её нет
output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

# Строим график
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(by_year["Year"], by_year["gdp_per_capita"], marker="o", linewidth=2)
ax.set_xlabel("Год", fontsize=12)
ax.set_ylabel("Международные доллары на человека", fontsize=12)
ax.set_title("Медиана ВВП на душу населения", fontsize=14, fontweight="bold")
ax.grid(True, alpha=0.3)
plt.xticks(rotation=45)
fig.tight_layout()

# Сохраняем график в PNG
plot_path = output_dir / "gdp_per_capita.png"
fig.savefig(plot_path, dpi=150, bbox_inches="tight")
plt.close(fig)

print(f"Файл {plot_path} успешно создан!")
