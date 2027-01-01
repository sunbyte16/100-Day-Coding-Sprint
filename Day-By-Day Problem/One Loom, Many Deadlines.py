import sys, heapq
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    D = [min(int(x), n) for x in data[1:1+n]]
    P = [int(x) for x in data[1+n:1+2*n]]
    size = 1
    while size < n + 1: size *= 2
    BIG = 1 << 62
    sm = [0]*(2*size)
    mp = [0]*(2*size)
    for i in range(size):
        if 1 <= i <= n:
            sm[size+i] = 1; mp[size+i] = 1
        else:
            sm[size+i] = 0; mp[size+i] = 0 if i == 0 else BIG
    for i in range(size-1, 0, -1):
        l = 2*i; r = l+1
        sm[i] = sm[l] + sm[r]
        a = mp[l]; b = sm[l] + mp[r]
        mp[i] = a if a < b else b
    SH = 18
    MASK = (1 << SH) - 1
    pm = [BIG]*(2*size)
    heaps = [[] for _ in range(n+2)]
    removed = [False]*n
    def settree(d, delta):
        i = size + d
        sm[i] += delta; mp[i] += delta
        i >>= 1
        while i:
            l = 2*i; r = l+1
            sm[i] = sm[l] + sm[r]
            a = mp[l]; b = sm[l] + mp[r]
            mp[i] = a if a < b else b
            i >>= 1
    def setleaf(d):
        h = heaps[d]
        while h and removed[h[0] & MASK]: heapq.heappop(h)
        i = size + d
        pm[i] = h[0] if h else BIG
        i >>= 1
        while i:
            a = pm[2*i]; b = pm[2*i+1]
            pm[i] = a if a < b else b
            i >>= 1
    def query(a, b):
        res = BIG
        a += size; b += size + 1
        while a < b:
            if a & 1:
                if pm[a] < res: res = pm[a]
                a += 1
            if b & 1:
                b -= 1
                if pm[b] < res: res = pm[b]
            a >>= 1; b >>= 1
        return res
    total = 0; cnt = 0; out = []
    for i in range(n):
        d = D[i]
        heapq.heappush(heaps[d], (P[i] << SH) | i)
        setleaf(d)
        settree(d, -1)
        total += P[i]; cnt += 1
        if mp[1] < 0:
            node = 1; acc = 0
            while node < size:
                l = 2*node
                if acc + mp[l] < 0: node = l
                else:
                    acc += sm[l]; node = l+1
            p = node - size
            v = query(1, p)
            j = v & MASK
            removed[j] = True
            total -= v >> SH; cnt -= 1
            settree(D[j], 1)
            setleaf(D[j])
        out.append(total)
    best = BIG
    for d in range(1, n+1):
        h = heaps[d]
        while h and removed[h[0] & MASK]: heapq.heappop(h)
        if h and (h[0] >> SH) < best: best = h[0] >> SH
    out.append("%d %d" % (cnt, best))
    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()
