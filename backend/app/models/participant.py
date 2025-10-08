from sqlalchemy import Column, String, Integer, Date, Enum, DateTime
from sqlalchemy.sql import func
from app.core.database import Base
import enum
import uuid


class StudyGroupEnum(str, enum.Enum):
    TREATMENT = "treatment"
    CONTROL = "control"


class StatusEnum(str, enum.Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    WITHDRAWN = "withdrawn"


class GenderEnum(str, enum.Enum):
    F = "F"
    M = "M"
    OTHER = "Other"


class Participant(Base):
    __tablename__ = "participants"

    participant_id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    subject_id = Column(String, unique=True, index=True, nullable=False)
    study_group = Column(Enum(StudyGroupEnum), nullable=False)
    enrollment_date = Column(Date, nullable=False)
    status = Column(Enum(StatusEnum), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(Enum(GenderEnum), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<Participant {self.subject_id}>"
