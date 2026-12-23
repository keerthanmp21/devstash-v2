import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { render, screen } from '@testing-library/react'
import { createMemoryRouter, RouterProvider } from 'react-router'

import { routes } from '@/routes'

function renderAt(path: string) {
  // A fresh client per test so cached results never leak between tests; retry off so an error
  // shows immediately instead of after three backoff attempts.
  const client = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  const router = createMemoryRouter(routes, { initialEntries: [path] })
  return render(
    <QueryClientProvider client={client}>
      <RouterProvider router={router} />
    </QueryClientProvider>,
  )
}

describe('HealthPage', () => {
  it('shows the health result from /api/healthz', async () => {
    const fetchMock = vi.fn().mockResolvedValue(Response.json({ status: 'ok', environment: 'development' }))
    vi.stubGlobal('fetch', fetchMock)

    renderAt('/health')

    expect(await screen.findByText('ok')).toBeInTheDocument()
    expect(screen.getByText('development')).toBeInTheDocument()
    expect(fetchMock).toHaveBeenCalledWith('/api/healthz', expect.anything())
  })

  it('shows an error when the api is down', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response('', { status: 502, statusText: 'Bad Gateway' })))

    renderAt('/health')

    expect(await screen.findByText('unreachable')).toBeInTheDocument()
    expect(screen.getByText(/502 Bad Gateway/)).toBeInTheDocument()
  })

  it('redirects / to the health page', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(Response.json({ status: 'ok', environment: 'test' })))

    renderAt('/')

    expect(await screen.findByText('API health')).toBeInTheDocument()
  })
})
