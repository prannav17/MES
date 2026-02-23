from datetime import datetime

from pydantic import BaseModel, Field


class ComplaintCreateRequest(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    description: str = Field(min_length=10)
    category: str = Field(min_length=2, max_length=100)


class ComplaintResponse(BaseModel):
    id: int
    user_id: int
    title: str
    description: str
    category: str
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
