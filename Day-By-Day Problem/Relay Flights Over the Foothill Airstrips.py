import sys
import heapq

def solve():
    data = iter(map(int, sys.stdin.buffer.read().split()))

    n = next(data)
    k = next(data)

    a = [0] * n
    t = [0] * n
    o = [0] * n

    for i in range(n):
        a[i] = next(data)
        t[i] = next(data)
        o[i] = next(data)

    S = 1
    while S < n:
        S <<= 1

    INF = 10**30
    dist = [INF] * (n + 2 * S)
    visited = bytearray(n + 2 * S)
    pq = []

    for _ in range(k):
        x = next(data) - 1
        s = next(data)

        arrival = max(s, o[x])

        if arrival < dist[x]:
            dist[x] = arrival
            heapq.heappush(pq, (arrival, x))

    while pq:
        d, u = heapq.heappop(pq)

        if visited[u]:
            continue

        visited[u] = 1

        if u < n:
            # Send flights to the reachable interval.
            l = S + max(0, u - a[u])
            r = S + min(n, u + a[u] + 1)
            nd = d + t[u]

            while l < r:
                if l & 1:
                    v = n + l
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))
                    l += 1

                if r & 1:
                    r -= 1
                    v = n + r
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))

                l >>= 1
                r >>= 1

        else:
            v = u - n

            if v >= S:
                pos = v - S

                if pos < n:
                    arrival = max(d, o[pos])

                    if arrival < dist[pos]:
                        dist[pos] = arrival
                        heapq.heappush(pq, (arrival, pos))

            else:
                lc = n + 2 * v
                rc = lc + 1

                if d < dist[lc]:
                    dist[lc] = d
                    heapq.heappush(pq, (d, lc))

                if d < dist[rc]:
                    dist[rc] = d
                    heapq.heappush(pq, (d, rc))

    answer = []
    reached = 0
    latest_time = -1
    latest_strip = 0

    for i in range(n):
        if dist[i] == INF:
            answer.append(-1)
        else:
            answer.append(dist[i])
            reached += 1

            if dist[i] > latest_time:
                latest_time = dist[i]
                latest_strip = i + 1

    print(*answer)
    print(reached, latest_strip)


if __name__ == "__main__":
    solve()
