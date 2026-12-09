# src/day3_pipeline/pipeline.py
import logging

import pandas as pd

from .cleaner import clean_indicator
from .config import Settings
from .loader import load_gdp, load_population

logger = logging.getLogger(__name__)


def analyze_merge_coverage(joined: pd.DataFrame) -> dict:
    """Анализирует покрытие merge и возвращает статистику по источникам."""
    coverage = joined["_merge"].value_counts().to_dict()

    # Детализация по годам
    year_coverage = joined.groupby(["Year", "_merge"]).size().unstack(fill_value=0)

    logger.info("Детальное покрытие по годам:")
    for year in sorted(year_coverage.index):
        row = year_coverage.loc[year]
        logger.info(
            "Год %d: both=%d, left_only=%d, right_only=%d",
            year,
            row.get("both", 0),
            row.get("left_only", 0),
            row.get("right_only", 0),
        )
    return {
        "total_coverage": coverage,
        "yearly_breakdown": year_coverage.to_dict(),
        "matched_count": coverage.get("both", 0),
        "population_only": coverage.get("left_only", 0),
        "gdp_only": coverage.get("right_only", 0),
    }


def run_pipeline(settings: Settings) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Основной pipeline: загрузка → очистка → объединение → агрегация."""
    # 1. Загрузка данных
    population = load_population(settings.population_csv)
    gdp = load_gdp(settings.gdp_csv)
    # 2. Очистка данных
    population_clean = clean_indicator(population, "population")
    gdp_clean = clean_indicator(gdp, "gdp_per_capita")
    # 3. Проверка ключей
    keys = ["Code", "Year"]
    assert population_clean[keys].notna().all().all(), (
        "Пропуски в ключах Code/Year в данных населения"
    )
    assert gdp_clean[keys].notna().all().all(), (
        "Пропуски в ключах Code/Year в данных ВВП"
    )
    assert not population_clean.duplicated(keys).any(), (
        "Дубликаты ключа Code+Year в данных населения"
    )
    assert not gdp_clean.duplicated(keys).any(), (
        "Дубликаты ключа Code+Year в данных ВВП"
    )

    logger.info("Ключи проверены: пропуски и дубликаты отсутствуют")
    # 4. Объединение данных
    joined = population_clean.merge(
        gdp_clean,
        on=keys,
        how="outer",
        validate="one_to_one",
        indicator=True,
    )
    # 5. Анализ покрытия merge — НОВЫЙ ВЫЗОВ
    analyze_merge_coverage(joined)
    matched = joined.loc[joined["_merge"] == "both"].drop(columns="_merge")

    # 6. Извлечение только совпадающих записей
    matched = joined.loc[joined["_merge"] == "both"].drop(columns="_merge")
    if matched.empty:
        raise ValueError("Нет совпадающих Code + Year между источниками")
    # 7. Агрегация данных
    by_year = matched.groupby("Year", as_index=False)["gdp_per_capita"].median()
    logger.info("Агрегировано %d уникальных лет", len(by_year))
    return matched, by_year
