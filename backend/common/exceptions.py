from rest_framework import status
from rest_framework.exceptions import APIException


class BusinessException(APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = "Business validation failed."


class ResourceNotFoundException(APIException):
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = "Requested resource not found."


class ConflictException(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "Conflict occurred."