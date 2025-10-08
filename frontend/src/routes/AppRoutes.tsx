import { Suspense, lazy } from 'react'
import { Routes, Route } from 'react-router-dom'
import { ROUTES } from '@/constants'
import { LoadingScreen } from '@/components/shared/loaders'
import { ProtectedRoutes } from './ProtectedRoutes'
const Home = lazy(() => import('@/pages/Home'))
const Signin = lazy(() => import('@/pages/Signin'))
const Signup = lazy(() => import('@/pages/Signup'))
const NotFound = lazy(() => import('@/pages/NotFound'))

export const AppRoutes = () => {
  return (
    <Suspense fallback={<LoadingScreen />}>
      <Routes>
        <Route path={ROUTES.SIGNUP} element={<Signup />} />
        <Route path={ROUTES.SIGNIN} element={<Signin />} />
        <Route element={<ProtectedRoutes redirectTo={ROUTES.SIGNIN} />}>
          <Route path={ROUTES.HOME} element={<Home />} />
        </Route>
        <Route path="*" element={<NotFound />} />
      </Routes>
    </Suspense>
  )
}
