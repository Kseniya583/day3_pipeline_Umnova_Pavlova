class AppError(Exception):
    "Базовая ожидаемая ошибка приложения."


class ConfigurationError(AppError):
    "Недопустимая конфигурация приложения."
