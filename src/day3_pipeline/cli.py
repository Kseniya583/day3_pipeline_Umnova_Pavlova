# src/day3_pipeline/cli.py
import logging

from day3_pipeline.config import load_settings
from day3_pipeline.pipeline import run_pipeline


def main():
    try:
        settings = load_settings()
        logging.basicConfig(
            level=settings.log_level,
            format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        )
        run_pipeline(settings)
    except Exception as e:
        logging.error(f"Ошибка при обработке данных: {e}")
        raise SystemExit(1) from None  # Явное указание: исключение не связано с e


if __name__ == "__main__":
    raise SystemExit(main())
