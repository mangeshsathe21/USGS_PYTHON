from fastapi import APIRouter, HTTPException, status
import requests
import os
from dotenv import load_dotenv
import httpx
import json
from collections import defaultdict
load_dotenv(override=True)

usgs_health_check_router = APIRouter()
usgs_data_read_router = APIRouter()

@usgs_health_check_router.get("/usgshealthcheck")
async def usgs_health_check():
    
    try:
        print(os.getenv("USGS_API_URL"))
        response = await httpx.AsyncClient().head(os.getenv("USGS_API_URL"))
        print(response.status_code)
        if response.status_code == 200:
            return {"status_code": status.HTTP_200_OK, "detail" : "USGS Service is Up and Running"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="USGS Service is Down1")
    except Exception:
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="USGS Service is Down2")

@usgs_data_read_router.get("/usgs/fetchdata")
def fetch_usgs_data():
    return {"SUCCESS"}