class DomainError(Exception):
    def __init__(self, message: str, status_code: int = 400) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class InvalidActivationKeyError(DomainError):
    def __init__(self, message: str = "Неверный или уже использованный ключ активации") -> None:
        super().__init__(message, status_code=401)


class NoFreeVmError(DomainError):
    def __init__(self, message: str = "Все прокси заняты") -> None:
        super().__init__(message, status_code=503)


class InvalidDisconnectError(DomainError):
    def __init__(self, message: str = "Неверные данные для отключения") -> None:
        super().__init__(message, status_code=400)
