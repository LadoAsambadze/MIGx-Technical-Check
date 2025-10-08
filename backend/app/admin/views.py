# app/admin/views.py
from sqladmin import ModelView
from app.models.user import User
from app.models.participant import Participant


class UserAdmin(ModelView, model=User):
    name = "User"
    name_plural = "Users"
    icon = "fa-solid fa-user"

    column_list = [User.id, User.email, User.is_active, User.created_at]
    column_searchable_list = [User.email]
    column_sortable_list = [User.id, User.email, User.created_at]
    column_default_sort = [(User.created_at, True)]

    form_excluded_columns = [User.hashed_password, User.created_at, User.updated_at]
    column_details_exclude_list = [User.hashed_password]

    can_create = True
    can_edit = True
    can_delete = False
    can_view_details = True


class ParticipantAdmin(ModelView, model=Participant):
    name = "Participant"
    name_plural = "Participants"
    icon = "fa-solid fa-users"

    column_list = [
        Participant.participant_id,
        Participant.subject_id,
        Participant.study_group,
        Participant.status,
        Participant.age,
        Participant.enrollment_date,
    ]
    column_searchable_list = [Participant.subject_id]
    column_sortable_list = [Participant.subject_id, Participant.enrollment_date]
    column_default_sort = [(Participant.created_at, True)]

    form_excluded_columns = [
        Participant.participant_id,
        Participant.created_at,
        Participant.updated_at,
    ]

    can_create = True
    can_edit = True
    can_delete = True
    can_view_details = True
