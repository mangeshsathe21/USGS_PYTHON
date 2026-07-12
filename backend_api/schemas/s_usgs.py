
from pydantic import BaseModel, model_validator, Field

from datetime import datetime

class USGSAPISchema(BaseModel):
    magnitude: float = Field(..., description="Required numeric value between 0 and 10")
    starttime: datetime = Field(..., description="Start time in 2026-06-01T00:01:00")
    endtime: datetime = Field(..., description="End time in format 2026-06-01T00:01:00")
    
    @model_validator(mode="after")
    def validatetime(self):
        if self.starttime > self.endtime:
            raise ValueError("Start time should be less than End time")
        return self