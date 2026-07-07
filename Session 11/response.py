from fastapi import HTTPException, status, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime

class CreateResponse(BaseModel):
    status_code : int 
    message: str
    data : Optional[Any] = None
    errors: Optional[Any] = None
    time_stamps: str
    path: str

def create_response(request: Request, status_code: int , message: str, data = None, errors = None):
    return CreateResponse(
        status_code = status_code,
        message = message,
        data = data,
        errors = errors,
        time_stamps = datetime.now().isoformat(),
        path = request.url.path
    ).model_dump()

def register_exception_handler(app):
    @app.exception_handler(Exception)
    async def create_exception(request: Request, exc: Exception):
        response = create_response(request, status.HTTP_500_INTERNAL_SERVER_ERROR, "Failed", error = str(exc))
        return JSONResponse(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            content = response
        )
    
    @app.exception_handler(HTTPException)
    async def create_HTTP(request: Request, exc: HTTPException):
        response = create_response(request, exc.status_code, "Failed", error = exc.detail)
        return JSONResponse(
            status_code = status.HTTP_404_NOT_FOUND,
            content = response
        )
    
    @app.exception_handler(RequestValidationError)
    async def create_requestvalid(request: Request, exc: RequestValidationError):
        response = create_response(request, status.HTTP_422_UNPROCESSABLE_CONTENT, "Failed", error = exc.errors())
        return JSONResponse(
            status_code = status.HTTP_422_UNPROCESSABLE_CONTENT,
            content = response
        )