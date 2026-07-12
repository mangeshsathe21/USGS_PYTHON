from fastapi import APIRouter, HTTPException, status, Depends
import requests
from datetime import datetime
import os
from dotenv import load_dotenv
import httpx
import json
from collections import defaultdict
from schemas.s_usgs import USGSAPISchema
load_dotenv(override=True)

usgs_health_check_router = APIRouter()
usgs_data_read_router = APIRouter()

@usgs_health_check_router.get("/usgshealthcheck")
async def usgs_health_check():
    try:
        response = await httpx.AsyncClient().head(os.getenv("USGS_API_URL"))
        if response.status_code == 200:
            return {"status_code": status.HTTP_200_OK, "detail" : "USGS Service is Up and Running"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="USGS Service is Down1")
    except Exception:
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="USGS Service is Down2")

@usgs_data_read_router.get("/feed")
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
        return usgs_data.json()
    except ValueError as e:
        return{"error" : e}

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
        return getcount.json()
    except Exception:
        raise Exception("Unable to fetch count")