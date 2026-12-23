import { Navigate, type RouteObject } from 'react-router'

import { Layout, NotFound } from '@/components/layout'
import { HealthPage } from '@/features/health/HealthPage'

// Exported as data (not a component) so tests can mount the same routes in a memory router.
export const routes: RouteObject[] = [
  {
    path: '/',
    element: <Layout />,
    children: [
      { index: true, element: <Navigate to="/health" replace /> },
      { path: 'health', element: <HealthPage /> },
      { path: '*', element: <NotFound /> },
    ],
  },
]
