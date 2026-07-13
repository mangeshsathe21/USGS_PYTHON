
from pydantic import BaseModel, model_validator, Field
from fastapi import status
from datetime import datetime
from typing import Any

class USGSAPISchema(BaseModel):
    magnitude: float = Field(..., description="Required numeric value between 0 and 10")
    starttime: datetime = Field(..., description="Start time in 2026-06-01T00:01:00")
    endtime: datetime = Field(..., description="End time in format 2026-06-01T00:01:00")
    
    @model_validator(mode="after")
    def validatetime(self):
        if self.starttime > self.endtime:
            raise ValueError("Start time should be less than End time")
        return self 

class USGSAPIResponseSchema(BaseModel):
   http_status_code : int
   message : str
   data : Any = {}

    