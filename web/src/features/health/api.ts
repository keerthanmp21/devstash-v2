import { queryOptions } from '@tanstack/react-query'

import { apiGet } from '@/lib/api'

/** Mirrors the `Health` response model in api/app/routes/health.py. */
export interface Health {
  status: 'ok'
  environment: string
}

export const healthQueryOptions = queryOptions({
  queryKey: ['health'],
  // TanStack Query passes an AbortSignal so a request is cancelled when the page unmounts.
  queryFn: ({ signal }) => apiGet<Health>('/api/healthz', { signal }),
})
