import os
from dataclasses import dataclass
from pathlib import Path

from day3_pipeline.errors import ConfigurationError


@dataclass(frozen=True)
class Settings:
    population_csv: Path
    gdp_csv: Path
    output_dir: Path
    log_level: str


def load_settings() -> Settings:
    level = os.getenv("LOG_LEVEL", "INFO").upper()
    if level not in {"DEBUG", "INFO", "WARNING", "ERROR"}:
        raise ConfigurationError(f"Недопустимый LOG_LEVEL: {level}")
    return Settings(
        population_csv=Path(os.getenv("POPULATION_CSV", "data/population.csv")),
        gdp_csv=Path(os.getenv("GDP_CSV", "data/gdp_per_capita.csv")),
        output_dir=Path(os.getenv("OUTPUT_DIR", "output")),
        log_level=level,
    )
