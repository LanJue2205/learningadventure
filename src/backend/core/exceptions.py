class AppError(Exception):
    """Base exception for the application."""
    
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class PermissionDeniedError(AppError):
    def __init__(self, message: str = "Permission Denied"):
        super().__init__(message)
        self.message = message
class ValidationError(AppError):
    def __init__(self, message: str = "Validation Error"):
        super().__init__(message)
        self.message = message


class DatabaseError(AppError):
    def __init__(self, message: str = "Database Error"):
        super().__init__(message)
        self.message = message


class ObjectNotFoundError(AppError):
    def __init__(self, message: str = "Object Not Found"):
        super().__init__(message)
        self.message = message

class SessionExpiredError(AppError):
    def __init__(self, message: str = "Session Expired"):
        super().__init__(message)
        self.message = message

class UnauthorizedError(AppError):
    def __init__(self, message: str = "Unauthorized"):
        super().__init__(message)
        self.message = message

class JSONParsingError(AppError):
    def __init__(self, message: str = "JSON Parsing Error"):
        super().__init__(message)
        self.message = message
class InvalidSessionError(AppError):
    def __init__(self, message: str = "Invalid Session"):
        super().__init__(message)
        self.message = message