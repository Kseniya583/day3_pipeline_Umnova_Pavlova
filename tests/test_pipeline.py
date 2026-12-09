import pandas as pd

from day3_pipeline import Settings
from day3_pipeline.pipeline import run_pipeline


def test_merge_coverage_analysis(tmp_path):
    """Тест: анализ покрытия merge."""
    # Создаём тестовые данные с неполным покрытием
    population_data = pd.DataFrame(
        {
            "Code": ["AAA", "BBB", "CCC", "DDD"],
            "Year": [2020, 2020, 2021, 2022],
            "population": [100, 200, 300, 400],
        }
    )
    gdp_data = pd.DataFrame(
        {
            "Code": ["AAA", "BBB", "EEE", "FFF"],
            "Year": [2020, 2020, 2020, 2021],
            "gdp_per_capita": [10, 20, 30, 40],
        }
    )

    # Сохраняем во временные файлы
    pop_file = tmp_path / "pop_test.csv"
    gdp_file = tmp_path / "gdp_test.csv"
    population_data.to_csv(pop_file, index=False)
    gdp_data.to_csv(gdp_file, index=False)

    settings = Settings(
        population_csv=pop_file,
        gdp_csv=gdp_file,
        output_dir=tmp_path,
        log_level="INFO",
    )

    matched, by_year = run_pipeline(settings)

    # Проверяем покрытие
    assert len(matched) == 2  # Только AAA-2020 и BBB-2020
    assert "CCC" not in matched["Code"].values  # Нет в ВВП
    assert "DDD" not in matched["Code"].values  # Нет в ВВП
    assert "EEE" not in matched["Code"].values  # Нет в населении
    assert "FFF" not in matched["Code"].values  # Нет в населении

    # Проверяем агрегацию
    assert len(by_year) == 1  # Один уникальный год (2020)
    assert by_year.iloc[0]["gdp_per_capita"] == 15  # Медиана (10+20)/2
