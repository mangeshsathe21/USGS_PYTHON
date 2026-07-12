from fastapi import APIRouter
from app.v1 import usgs

api_router = APIRouter()
api_router.include_router(usgs.usgs_health_check_router, prefix="/usgs/healthcheck", tags=["USGS-HEALTH-CHECK"])

api_router.include_router(usgs.usgs_data_read_router, prefix="/usgs/fetch", tags = ["USGS-FETCH-DATA"])
api_router.include_router(usgs.usgs_data_read_router, prefix="/usgs/getcount", tags=["USGS-FETCH-DATA"])

