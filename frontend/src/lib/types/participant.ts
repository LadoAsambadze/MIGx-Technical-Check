export interface Participant {
  participant_id: string
  subject_id: string
  study_group: 'treatment' | 'control'
  enrollment_date: string
  status: 'active' | 'completed' | 'withdrawn'
  age: number
  gender: 'F' | 'M' | 'Other'
}

export interface CreateParticipantData {
  subject_id: string
  study_group: 'treatment' | 'control'
  enrollment_date: string
  status: 'active' | 'completed' | 'withdrawn'
  age: number
  gender: 'F' | 'M' | 'Other'
}

// ✅ Fixed — use type alias instead of empty interface
export type UpdateParticipantData = Partial<CreateParticipantData>
