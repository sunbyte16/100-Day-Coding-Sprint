# Enter your code here. Read input from STDIN. Print output to STDOUT

import sys
from array import array


def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    it = iter(data)

    n = next(it)
    q = next(it)

    parent = [0] * (n + 1)
    rating = [0] * (n + 1)
    children = [[] for _ in range(n + 1)]

    root = 0

    for _ in range(n):
        s = next(it)
        p = next(it)
        r = next(it)

        parent[s] = p
        rating[s] = r

        if p == 0:
            root = s
        else:
            children[p].append(s)

    values = sorted(set(rating[1:]))
    m = len(values)
    rank = {x: i for i, x in enumerate(values)}

    lc = array('i', [0])
    rc = array('i', [0])
    cnt = array('i', [0])
    sm = array('q', [0])

    def update(prev, lo, hi, pos, val):
        node = len(cnt)

        lc.append(lc[prev])
        rc.append(rc[prev])
        cnt.append(cnt[prev] + 1)
        sm.append(sm[prev] + val)

        if lo == hi:
            return node

        mid = (lo + hi) >> 1

        if pos <= mid:
            lc[node] = update(lc[prev], lo, mid, pos, val)
        else:
            rc[node] = update(rc[prev], mid + 1, hi, pos, val)

        return node

    version = array('i', [0]) * (n + 1)

    stack = [root]

    version[root] = update(
        0, 0, m - 1, rank[rating[root]], rating[root]
    )

    while stack:
        u = stack.pop()

        for v in children[u]:
            version[v] = update(
                version[u],
                0,
                m - 1,
                rank[rating[v]],
                rating[v]
            )
            stack.append(v)

    def query(u, v, k):
        a = version[v]
        b = version[parent[u]]

        k = min(k, cnt[a] - cnt[b])

        ans = 0
        lo = 0
        hi = m - 1

        while lo < hi:
            mid = (lo + hi) >> 1

            ra = rc[a]
            rb = rc[b]

            right_count = cnt[ra] - cnt[rb]
            right_sum = sm[ra] - sm[rb]

            if k <= right_count:
                a = ra
                b = rb
                lo = mid + 1
            else:
                ans += right_sum
                k -= right_count

                a = lc[a]
                b = lc[b]
                hi = mid

        weakest = values[lo]
        ans += k * weakest

        return ans, weakest

    output = []

    for _ in range(q):
        u = next(it)
        v = next(it)
        k = next(it)

        total, weakest = query(u, v, k)
        output.append(f"{total} {weakest}")

    sys.stdout.write("\n".join(output))


if __name__ == "__main__":
    solve()
