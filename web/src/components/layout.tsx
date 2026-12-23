import { Outlet } from 'react-router'

export function Layout() {
  return (
    <main className="flex min-h-svh flex-col items-center justify-center gap-6 p-6">
      <h1 className="text-2xl font-semibold tracking-tight">DevStash v2</h1>
      <Outlet />
    </main>
  )
}

export function NotFound() {
  return <p className="text-muted-foreground">Page not found.</p>
}
