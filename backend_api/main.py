from fastapi import FastAPI
from app.v1.router import api_router
from core.exceptions import AppException, app_exception_handler

app = FastAPI(
    title= "USGS - REACT - FASTAPI - LLM Integration",
    description=  "USGS - REACT - FASTAPI - LLM Integration Description",
    version= "0.0.1-beta",
    summary= "USGS - REACT - FASTAPI - LLM Integration Summary",
    terms_of_service= "USGS - REACT - FASTAPI - LLM Integration TOS",
    contact={
        "name" : "Mangesh Sathe",
        "email" : "connect.mangeshsathe@gmail.com"
    }
)

app.include_router(api_router, prefix="/api/v1")
app.add_exception_handler(AppException, app_exception_handler)