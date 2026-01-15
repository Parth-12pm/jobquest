from pydantic import BaseModel, ConfigDict
from uuid import UUID
from typing import Optional


class JobBase(BaseModel):
    title: str
    description: str
    company: str
    salary: float
    is_active: bool


class JobCreate(JobBase):
    pass


class JobRead(JobBase):
    id: UUID
    model_config = ConfigDict(from_attributes=True)


class JobUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    company: Optional[str] = None
    salary: Optional[float] = None
    is_active: Optional[bool] = None
    
    model_config = ConfigDict(from_attributes=True)