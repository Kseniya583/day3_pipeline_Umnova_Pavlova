# tests/test_cleaner.py
import pandas as pd
import pytest

from day3_pipeline.cleaner import clean_indicator

# Создаём ожидаемый DataFrame с явным указанием float64 через 10.0
expected = pd.DataFrame(
    {
        "Code": ["AAA"],
        "Year": [2020],
        "population": [10.0],  # 10.0 гарантирует тип float64
    }
)
# Явно приводим столбец population к типу float64
expected = expected.astype({"population": "float64"})


def test_clean_rejects_conflicting_duplicate_keys():
    source = pd.DataFrame(
        {
            "Code": ["AAA", "AAA"],
            "Year": [2020, 2020],
            "population": [10, 11],
        }
    )
    with pytest.raises(ValueError, match="не уникален"):
        clean_indicator(source, "population")
