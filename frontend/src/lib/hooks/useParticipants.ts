import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { CACHE_CONFIG, QUERY_KEYS } from '@/constants'
import { participantService } from '../services'
import type {
  CreateParticipantData,
  Participant,
  UpdateParticipantData,
} from '../types/participant'
import type { ParticipantFormData } from '../types/participant-form'

export const useParticipants = () => {
  return useQuery({
    queryKey: QUERY_KEYS.PARTICIPANTS,
    queryFn: async () => {
      const res = await participantService.getAllParticipants()

      if (!res.data || !Array.isArray(res.data)) {
        throw new Error('Invalid participants data received from server')
      }

      return res.data
    },
    staleTime: CACHE_CONFIG.PARTICIPANTS?.STALE_TIME || 5 * 60 * 1000,
    gcTime: CACHE_CONFIG.PARTICIPANTS?.GC_TIME || 10 * 60 * 1000,
    refetchOnWindowFocus: true,
    refetchOnMount: false,
    retry: 2,
  })
}

export const useParticipant = (id: string) => {
  return useQuery({
    queryKey: [...QUERY_KEYS.PARTICIPANTS, id],
    queryFn: async () => {
      const res = await participantService.getParticipantById(id)

      if (!res.data || typeof res.data !== 'object') {
        throw new Error('Invalid participant data received from server')
      }

      return res.data
    },
    enabled: !!id,
    staleTime: CACHE_CONFIG.PARTICIPANTS?.STALE_TIME || 5 * 60 * 1000,
    gcTime: CACHE_CONFIG.PARTICIPANTS?.GC_TIME || 10 * 60 * 1000,
  })
}

export const useCreateParticipant = () => {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: async (data: CreateParticipantData) => {
      const res = await participantService.createParticipant(data)

      if (!res.data) {
        throw new Error('Invalid create participant response from server')
      }

      return res.data.data || res.data
    },
    onSuccess: newParticipant => {
      queryClient.setQueryData(
        QUERY_KEYS.PARTICIPANTS,
        (old: ParticipantFormData[] | undefined) => {
          if (!old) return [newParticipant]
          return [...old, newParticipant]
        }
      )
    },
  })
}

export const useUpdateParticipant = () => {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: async ({
      id,
      data,
    }: {
      id: string
      data: UpdateParticipantData
    }) => {
      const res = await participantService.updateParticipant(id, data)

      if (!res.data) {
        throw new Error('Invalid update participant response from server')
      }

      return res.data.data || res.data
    },
    onSuccess: (updatedParticipant, variables) => {
      queryClient.setQueryData(
        QUERY_KEYS.PARTICIPANTS,
        (old: Participant[] | undefined) => {
          if (!old) return [updatedParticipant]
          return old.map(p =>
            p.participant_id === variables.id ? updatedParticipant : p
          )
        }
      )

      queryClient.setQueryData(
        [...QUERY_KEYS.PARTICIPANTS, variables.id],
        updatedParticipant
      )
    },
  })
}

export const useDeleteParticipant = () => {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: async (id: string) => {
      const res = await participantService.deleteParticipant(id)
      return res.data
    },
    onSuccess: (_, id) => {
      queryClient.setQueryData(
        QUERY_KEYS.PARTICIPANTS,
        (old: Participant[] | undefined) => {
          if (!old) return []
          return old.filter(p => p.participant_id !== id)
        }
      )

      queryClient.removeQueries({ queryKey: [...QUERY_KEYS.PARTICIPANTS, id] })
    },
  })
}
