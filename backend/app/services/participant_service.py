from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.participant import Participant
from app.schemas.participants import CreateParticipantRequest, UpdateParticipantRequest
from typing import List


class ParticipantService:
    @staticmethod
    def get_all_participants(db: Session) -> List[Participant]:
        try:
            return db.query(Participant).order_by(Participant.created_at.desc()).all()
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error fetching participants: {str(e)}",
            )

    @staticmethod
    def get_participant_by_id(db: Session, participant_id: str) -> Participant:
        participant = (
            db.query(Participant)
            .filter(Participant.participant_id == participant_id)
            .first()
        )
        if not participant:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Participant not found",
            )
        return participant

    @staticmethod
    def create_participant(
        db: Session, participant_data: CreateParticipantRequest
    ) -> Participant:
        existing_participant = (
            db.query(Participant)
            .filter(Participant.subject_id == participant_data.subject_id)
            .first()
        )
        if existing_participant:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Subject ID already exists",
            )
        new_participant = Participant(
            subject_id=participant_data.subject_id,
            study_group=participant_data.study_group,
            enrollment_date=participant_data.enrollment_date,
            status=participant_data.status,
            age=participant_data.age,
            gender=participant_data.gender,
        )
        try:
            db.add(new_participant)
            db.commit()
            db.refresh(new_participant)
            return new_participant
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error creating participant: {str(e)}",
            )

    @staticmethod
    def update_participant(
        db: Session, participant_id: str, participant_data: UpdateParticipantRequest
    ) -> Participant:
        participant = ParticipantService.get_participant_by_id(db, participant_id)
        if (
            participant_data.subject_id
            and participant_data.subject_id != participant.subject_id
        ):
            existing = (
                db.query(Participant)
                .filter(
                    Participant.subject_id == participant_data.subject_id,
                    Participant.participant_id != participant_id,
                )
                .first()
            )
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Subject ID already exists",
                )
        update_data = participant_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(participant, field, value)
        try:
            db.commit()
            db.refresh(participant)
            return participant
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error updating participant: {str(e)}",
            )

    @staticmethod
    def delete_participant(db: Session, participant_id: str) -> None:
        participant = ParticipantService.get_participant_by_id(db, participant_id)
        try:
            db.delete(participant)
            db.commit()
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error deleting participant: {str(e)}",
            )
