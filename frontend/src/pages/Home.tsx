import { useState } from 'react'
import {
  useCreateParticipant,
  useDeleteParticipant,
  useParticipants,
  useUpdateParticipant,
} from '@/lib/hooks'
import type { Participant } from '@/lib/types/participant'
import type { ParticipantFormData } from '@/lib/types/participant-form'

import { ParticipantHeader, MetricsCards } from '@/components/pages/home'
import { ParticipantTable } from '@/components/pages/home/ParticipantTable'
import { ParticipantFormModal } from '@/components/pages/home/ParticipantFormModal'

const Home = () => {
  const [isFormModalOpen, setIsFormModalOpen] = useState(false)
  const [editingParticipant, setEditingParticipant] =
    useState<Participant | null>(null)

  const { data: participants = [], isLoading, error } = useParticipants()
  const createParticipant = useCreateParticipant()
  const updateParticipant = useUpdateParticipant()
  const deleteParticipant = useDeleteParticipant()

  const handleFormSubmit = async (data: ParticipantFormData) => {
    try {
      if (editingParticipant) {
        await updateParticipant.mutateAsync({
          id: editingParticipant.participant_id,
          data,
        })
      } else {
        await createParticipant.mutateAsync(data)
      }
      handleCloseFormModal()
    } catch (err) {
      console.error('Error saving participant:', err)
    }
  }

  const handleEdit = (participant: Participant) => {
    setEditingParticipant(participant)
    setIsFormModalOpen(true)
  }

  const handleDelete = async (participantId: string) => {
    try {
      await deleteParticipant.mutateAsync(participantId)
    } catch (err) {
      console.error('Error deleting participant:', err)
    }
  }

  const handleAddNew = () => {
    setEditingParticipant(null)
    setIsFormModalOpen(true)
  }

  const handleCloseFormModal = () => {
    setIsFormModalOpen(false)
    setEditingParticipant(null)
  }

  if (isLoading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-lg">Loading participants...</div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-lg text-red-600">
          Error loading participants: {error.message}
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <ParticipantHeader onAddClick={handleAddNew} />

      <div className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
        <MetricsCards participants={participants} />
        <ParticipantTable
          participants={participants}
          onEdit={handleEdit}
          onDelete={handleDelete}
          isDeleting={deleteParticipant.isPending}
        />
      </div>

      <ParticipantFormModal
        isOpen={isFormModalOpen}
        onClose={handleCloseFormModal}
        onSubmit={handleFormSubmit}
        editingParticipant={editingParticipant}
        isSubmitting={
          createParticipant.isPending || updateParticipant.isPending
        }
      />
    </div>
  )
}

export default Home
