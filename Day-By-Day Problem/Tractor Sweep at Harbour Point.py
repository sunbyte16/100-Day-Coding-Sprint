# Enter your code here. Read input from STDIN. Print output to STDOUT
import sys

def solve():
    input = sys.stdin.readline

    M, K, Q = map(int, input().split())

    bit = [0] * (M + 1)
    containers = {}

    def update(i, delta):
        while i <= M:
            bit[i] += delta
            i += i & -i

    def prefix_sum(i):
        total = 0
        while i > 0:
            total += bit[i]
            i -= i & -i
        return total

    def find_bay(x):
        idx = 0
        step = 1 << (M.bit_length() - 1)

        while step:
            nxt = idx + step

            if nxt <= M and bit[nxt] < x:
                idx = nxt
                x -= bit[nxt]

            step >>= 1

        return idx + 1

    # Read initial containers
    for _ in range(K):
        s, b, w = map(int, input().split())

        containers[s] = (b, w)
        update(b, w)

    results = []

    # Process events
    for _ in range(Q):
        event = list(map(int, input().split()))
        t = event[0]

        if t == 1:
            _, s, b, w = event

            # Remove old container if it exists
            if s in containers:
                old_b, old_w = containers[s]
                update(old_b, -old_w)

            # Add the new container
            containers[s] = (b, w)
            update(b, w)

        elif t == 2:
            _, s = event

            b, w = containers.pop(s)
            update(b, -w)

        else:
            _, x = event

            total = prefix_sum(M)

            if total < x:
                results.append("NONE")
            else:
                bay = find_bay(x)
                gathered = prefix_sum(bay)
                surplus = gathered - x

                results.append(f"{bay} {surplus}")

    sys.stdout.write("\n".join(results))


if __name__ == "__main__":
    solve() 
