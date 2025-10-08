from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.api.deps import get_db
from app.schemas.participants import (
    CreateParticipantRequest,
    UpdateParticipantRequest,
    ParticipantResponse,
    ParticipantCreateResponse,
    ParticipantUpdateResponse,
    ParticipantDeleteResponse,
)
from app.services.participant_service import ParticipantService
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter()


@router.get("/participants", response_model=List[ParticipantResponse])
def get_all_participants(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    participants = ParticipantService.get_all_participants(db)
    return participants


@router.get("/participants/{participant_id}", response_model=ParticipantResponse)
def get_participant(
    participant_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    participant = ParticipantService.get_participant_by_id(db, participant_id)
    return participant


@router.post(
    "/participants",
    response_model=ParticipantCreateResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_participant(
    participant_data: CreateParticipantRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    participant = ParticipantService.create_participant(db, participant_data)
    return ParticipantCreateResponse(
        status="success",
        message="Participant created successfully",
        data=participant,
    )


@router.put("/participants/{participant_id}", response_model=ParticipantUpdateResponse)
def update_participant(
    participant_id: str,
    participant_data: UpdateParticipantRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    participant = ParticipantService.update_participant(
        db, participant_id, participant_data
    )
    return ParticipantUpdateResponse(
        status="success",
        message="Participant updated successfully",
        data=participant,
    )


@router.delete(
    "/participants/{participant_id}", response_model=ParticipantDeleteResponse
)
def delete_participant(
    participant_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    ParticipantService.delete_participant(db, participant_id)
    return ParticipantDeleteResponse(
        status="success",
        message="Participant deleted successfully",
    )
