from fastapi import APIRouter, HTTPException, status, Depends
import requests
from datetime import datetime
import os
from dotenv import load_dotenv
import httpx
import json
from collections import defaultdict
from schemas.s_usgs import USGSAPISchema, USGSAPIResponseSchema
from core.exceptions import Exc_USGSCountError, Exc_USGSServiceDownError, Exc_USGSFetchError
load_dotenv(override=True)

usgs_health_check_router = APIRouter()
usgs_data_read_router = APIRouter()

@usgs_health_check_router.get("/usgshealthcheck")
async def usgs_health_check():
    try:
        response = await httpx.AsyncClient().head(os.getenv("USGS_API_URL"))
        
        if response.status_code == 200:
            return USGSAPIResponseSchema(
                http_status_code=status.HTTP_200_OK,
                message = "USGS Service is Up and Running",
                data = response.status_code
            )
    except httpx.RequestError as e:
       raise Exc_USGSServiceDownError(
           details_exceptions = str(e)
       )

@usgs_data_read_router.get("/feed", response_model=USGSAPIResponseSchema)
def fetch_usgs_data(params: USGSAPISchema = Depends()):
    try:
        usgs_data = requests.get(os.getenv("USGS_API_URL"),
                                 params={
                                      "format": "geojson",
                                     "minmagnitude":params.magnitude,
                                     "starttime":params.starttime.strftime("%Y-%m-%dT%H:%M:%S"),
                                     "endtime":params.endtime.strftime("%Y-%m-%dT%H:%M:%S")
                                 },
                                 timeout=30)
        return USGSAPIResponseSchema(
            http_status_code = status.HTTP_200_OK,
            message = "Data Fetched successfully",
            data = usgs_data.json()
            )
    except requests.RequestException as e:
        raise Exc_USGSFetchError(e)

@usgs_data_read_router.get("/feed/count")
def feed_count(params: USGSAPISchema = Depends()):
    try:
        getcount = requests.get(
            os.getenv("USGS_API_COUNT_URL"),
            params={
                "format": "geojson",
                "minmagnitude":params.magnitude,
                "starttime":params.starttime.strftime("%Y-%m-%dT%H:%M:%S"),
                "endtime":params.endtime.strftime("%Y-%m-%dT%H:%M:%S")
            },
            timeout=30
        )
        getcount.raise_for_status()
        return USGSAPIResponseSchema(
            http_status_code=status.HTTP_200_OK,
            message = "Data Fetched successfully",
            data = getcount.json()
        )
    except (requests.RequestException, ValueError) as e:
        raise Exc_USGSCountError(
            details_exceptions = str(e)
            ) 
    