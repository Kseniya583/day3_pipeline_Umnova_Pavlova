# src/day3_pipeline/cleaner.py
import logging

logger = logging.getLogger(__name__)


def clean_indicator(df, value_column):
    """
    Очищает данные: удаляет пропуски, отрицательные значения, дубликаты.
    Проверяет уникальность ключей (Code + Year).
    """
    keys = ["Code", "Year"]
    before = len(df)

    # Удаляем строки с пропусками в ключевых столбцах и целевом показателе
    result = df.dropna(subset=keys + [value_column]).copy()

    # Оставляем только положительные значения
    result = result[result[value_column] > 0]

    # Удаляем точные дубликаты
    result = result.drop_duplicates()

    # Проверяем уникальность ключей
    conflicts = result.duplicated(keys, keep=False)
    if conflicts.any():
        examples = result.loc[conflicts, keys].head(5).to_dict("records")
        raise ValueError(f"Ключ Code + Year не уникален: {examples}")

    logger.info(
        "Очистка %s: %d -> %d строк; исключено %d",
        value_column,
        before,
        len(result),
        before - len(result),
    )
    return result


def clean_population(df):
    """Очищает данные населения: удаляет пропуски, отрицательные значения, дубликаты."""
    return clean_indicator(df, "population")


def clean_gdp(df):
    """Очищает данные ВВП: удаляет пропуски, отрицательные значения, дубликаты."""
    return clean_indicator(df, "gdp_per_capita")
