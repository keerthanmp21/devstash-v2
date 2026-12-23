export class ApiError extends Error {
  readonly status: number

  constructor(status: number, message: string) {
    super(message)
    this.name = 'ApiError'
    this.status = status
  }
}

/**
 * GET a JSON endpoint on our api. Paths are relative ("/api/..."): the Vite proxy forwards them,
 * so the browser only ever sees its own origin.
 *
 * fetch() only rejects on network failure, so a 4xx/5xx is turned into an ApiError here;
 * otherwise TanStack Query would treat an error page as successful data.
 */
export async function apiGet<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(path, { ...init, headers: { Accept: 'application/json', ...init?.headers } })
  if (!response.ok) {
    throw new ApiError(response.status, `GET ${path} failed: ${response.status} ${response.statusText}`)
  }
  // The cast trusts the server's contract; the api validates its own output with a response model.
  return (await response.json()) as T
}
