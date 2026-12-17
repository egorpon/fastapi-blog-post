from core.exceptions import AppError
from fastapi import status

class UserNotFoundError(AppError):
    status_code = status.HTTP_404_NOT_FOUND
    message = "User not found"

class UserAlreadyExistsError(AppError):
    status_code = status.HTTP_409_CONFLICT
    message = "User already exists"