from pydantic import BaseModel, Field
from typing import Optional
from datetime import date, datetime
from enum import Enum


class StudyGroup(str, Enum):
    TREATMENT = "treatment"
    CONTROL = "control"


class Status(str, Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    WITHDRAWN = "withdrawn"


class Gender(str, Enum):
    F = "F"
    M = "M"
    OTHER = "Other"


class CreateParticipantRequest(BaseModel):
    subject_id: str = Field(..., min_length=1, max_length=50)
    study_group: StudyGroup
    enrollment_date: date
    status: Status
    age: int = Field(..., gt=0, le=120)
    gender: Gender


class UpdateParticipantRequest(BaseModel):
    subject_id: Optional[str] = Field(None, min_length=1, max_length=50)
    study_group: Optional[StudyGroup] = None
    enrollment_date: Optional[date] = None
    status: Optional[Status] = None
    age: Optional[int] = Field(None, gt=0, le=120)
    gender: Optional[Gender] = None


class ParticipantResponse(BaseModel):
    participant_id: str
    subject_id: str
    study_group: str
    enrollment_date: date
    status: str
    age: int
    gender: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ParticipantListResponse(BaseModel):
    status: str = "success"
    count: int
    data: list[ParticipantResponse]


class ParticipantCreateResponse(BaseModel):
    status: str = "success"
    message: str = "Participant created successfully"
    data: ParticipantResponse


class ParticipantUpdateResponse(BaseModel):
    status: str = "success"
    message: str = "Participant updated successfully"
    data: ParticipantResponse


class ParticipantDeleteResponse(BaseModel):
    status: str = "success"
    message: str = "Participant deleted successfully"
