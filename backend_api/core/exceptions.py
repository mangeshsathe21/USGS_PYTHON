from fastapi import Request, status
from fastapi.responses import JSONResponse

class AppException(Exception):
    def __init__(self, http_status_code:int, api_execution_code:str, details: str, message: str):
        self.http_status_code = http_status_code
        self.api_execution_code = api_execution_code
        self.details = details
        self.message = message

class Exc_USGSServiceDownError(AppException):
    def __init__(self, details_exceptions :str = ""):
        super().__init__(
            http_status_code = status.HTTP_503_SERVICE_UNAVAILABLE,
            api_execution_code = "SERVCIE_DOWN",
            details = details_exceptions,
            message = "API Service End Point is unreachable or misconfigured"
        )

class Exc_USGSFetchError(AppException):
    def __init__(self, details_exceptions :str = ""):
        super().__init__(
            http_status_code = status.HTTP_400_BAD_REQUEST,
            api_execution_code = "DATA_FETCH_ERROR",
            details = details_exceptions,
            message = "API Fetch Service End Point is unreactable or misconfigured"
        )

class Exc_USGSCountError(AppException):
        def __init__(self, details_exceptions :str = ""):
            super().__init__( 
            http_status_code = status.HTTP_400_BAD_REQUEST,
            api_execution_code = "COUNT_ERROR",
            details = details_exceptions,
            message = "API Count  Service End Point is unreactable or misconfigured"
        )

async def app_exception_handler(request: Request, exc:AppException):
    return JSONResponse(
        status_code = exc.http_status_code,
        content= {
            "http_status" : exc.http_status_code, 
            "api_execution_code"  :exc.api_execution_code,
            "details" :  exc.details,
            "message" : exc.message
        }
    )
