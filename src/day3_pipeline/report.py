# src/day3_pipeline/report.py
import logging
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

logger = logging.getLogger(__name__)


def write_report(
    matched: pd.DataFrame,
    by_year: pd.DataFrame,
    output_dir: Path,
) -> None:
    """Сохраняет результаты pipeline в Parquet-файлы и создаёт график."""
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        logger.info("Каталог вывода создан: %s", output_dir)

        # Сохранение Parquet
        matched.to_parquet(
            output_dir / "country_year.parquet",
            index=False,
        )
        by_year.to_parquet(
            output_dir / "gdp_per_capita_by_year.parquet",
            index=False,
        )
        logger.info("Parquet-файлы сохранены")

        # Построение графика — только если есть данные
        if not by_year.empty:
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.plot(
                by_year["Year"],
                by_year["gdp_per_capita"],
                marker="o",
                linewidth=2,
                markersize=4,
            )
            ax.set_xlabel("Год", fontsize=12)
            ax.set_ylabel("Международные доллары на человека", fontsize=12)
            ax.set_title(
                "Медиана ВВП на душу населения", fontsize=14, fontweight="bold"
            )
            ax.grid(True, alpha=0.3)
            plt.xticks(rotation=45)
            fig.tight_layout()

            # Сохранение графика
            plot_path = output_dir / "gdp_per_capita.png"
            fig.savefig(plot_path, dpi=150, bbox_inches="tight")
            plt.close(fig)
            logger.info("График сохранён: %s", plot_path)
        else:
            logger.warning("Нет данных для построения графика (by_year пуст)")
    except Exception as e:
        logger.error("Ошибка при сохранении отчёта: %s", e)
        raise
