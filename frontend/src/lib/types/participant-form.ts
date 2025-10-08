export interface ParticipantFormData {
  subject_id: string
  study_group: 'treatment' | 'control'
  enrollment_date: string
  status: 'active' | 'completed' | 'withdrawn'
  age: number
  gender: 'F' | 'M' | 'Other'
}

export const initialFormState = {
  subject_id: '',
  study_group: '',
  enrollment_date: '',
  status: '',
  age: '',
  gender: '',
}
