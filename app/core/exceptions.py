from fastapi import HTTPException, status

class BaseDomainException(HTTPException):
    def __init__(self, status_code: int, error_code: str, message: str, details: dict = None):
        super().__init__(status_code=status_code, detail={"error": error_code, "message": message, "details": details or {}})

class ReservationConflictException(BaseDomainException):
    def __init__(self, details: dict = None):
        super().__init__(status.HTTP_409_CONFLICT, "RESERVATION_CONFLICT", "Recurso indisponível neste período.", details)

class AccessDeniedException(BaseDomainException):
    def __init__(self, message: str):
        super().__init__(status.HTTP_403_FORBIDDEN, "ACCESS_DENIED", message)

class InvalidDurationException(BaseDomainException):
    def __init__(self, message: str):
        super().__init__(status.HTTP_400_BAD_REQUEST, "INVALID_DURATION", message)

class TerminalStateException(BaseDomainException):
    def __init__(self):
        super().__init__(status.HTTP_400_BAD_REQUEST, "TERMINAL_STATE", "Não é permitido alterar uma reserva finalizada ou cancelada.")