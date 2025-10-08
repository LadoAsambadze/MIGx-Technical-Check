import { LoadingScreen } from '@/components/shared/loaders'
import { ROUTES } from '@/constants'
import { useCurrentUser } from '@/lib/hooks/useAuth'
import { getAccessToken } from '@/lib/utils'
import { Navigate, Outlet } from 'react-router-dom'

interface ProtectedRouteProps {
  redirectTo?: string
  requiredRole?: string
}

export const ProtectedRoutes = ({
  redirectTo = ROUTES.SIGNIN,
}: ProtectedRouteProps) => {
  const token = getAccessToken()
  const { data: user, isLoading, isError } = useCurrentUser()

  if (!token) {
    return <Navigate to={redirectTo} replace />
  }

  if (isLoading) {
    return <LoadingScreen />
  }
  if (!user || isError) {
    return <Navigate to={redirectTo} replace />
  }

  return <Outlet />
}
