import { API_ENDPOINTS } from '@/constants'
import { api } from '../api'
import type {
  CreateParticipantData,
  UpdateParticipantData,
} from '../types/participant'

export const participantService = {
  getAllParticipants: () => api.get(API_ENDPOINTS.PARTICIPANTS.GET_ALL),

  getParticipantById: (id: string) =>
    api.get(`${API_ENDPOINTS.PARTICIPANTS.GET_BY_ID}/${id}`),

  createParticipant: (data: CreateParticipantData) =>
    api.post(API_ENDPOINTS.PARTICIPANTS.CREATE, data),

  updateParticipant: (id: string, data: UpdateParticipantData) =>
    api.put(`${API_ENDPOINTS.PARTICIPANTS.UPDATE}/${id}`, data),

  deleteParticipant: (id: string) =>
    api.delete(`${API_ENDPOINTS.PARTICIPANTS.DELETE}/${id}`),
}
