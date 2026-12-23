import { useQuery } from '@tanstack/react-query'

import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'

import { healthQueryOptions } from './api'

export function HealthPage() {
  const { data, error, isPending, isFetching, refetch } = useQuery(healthQueryOptions)

  return (
    <Card className="w-full max-w-md">
      <CardHeader>
        <CardTitle>API health</CardTitle>
        <CardDescription>
          Result of <code>GET /api/healthz</code>
        </CardDescription>
      </CardHeader>
      <CardContent className="flex flex-col gap-4">
        {isPending ? (
          <p className="text-muted-foreground">Checking…</p>
        ) : error ? (
          <div className="flex flex-col gap-2">
            <Badge variant="destructive">unreachable</Badge>
            <p className="text-sm text-muted-foreground">{error.message}</p>
          </div>
        ) : (
          <dl className="grid grid-cols-[auto_1fr] gap-x-4 gap-y-2 text-sm">
            <dt className="text-muted-foreground">Status</dt>
            <dd>
              <Badge>{data.status}</Badge>
            </dd>
            <dt className="text-muted-foreground">Environment</dt>
            <dd>{data.environment}</dd>
          </dl>
        )}
        <Button variant="outline" className="self-start" onClick={() => void refetch()} disabled={isFetching}>
          {isFetching ? 'Checking…' : 'Check again'}
        </Button>
      </CardContent>
    </Card>
  )
}
