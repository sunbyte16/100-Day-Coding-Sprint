# Enter your code here. Read input from STDIN. Print output to STDOUT
import sys
import heapq

def solve():
    data = iter(sys.stdin.buffer.read().split())
    q = int(next(data))

    heap = []
    batches = {}
    result = []

    for _ in range(q):
        day = int(next(data))
        event = next(data)

        if event == b'A':
            batch_id = int(next(data))
            expiry = int(next(data))
            doses = int(next(data))

            batches[batch_id] = [doses, expiry]
            heapq.heappush(heap, (expiry, batch_id))

        elif event == b'R':
            batch_id = int(next(data))

            if batch_id in batches:
                batches[batch_id][0] = 0

        else:  # U
            requested = int(next(data))
            supplied = 0
            last_id = -1

            while requested > 0 and heap:
                expiry, batch_id = heap[0]
                remaining, _ = batches[batch_id]

                # Remove spoiled or empty batches.
                if expiry < day or remaining == 0:
                    heapq.heappop(heap)
                    continue

                take = min(requested, remaining)

                supplied += take
                requested -= take
                remaining -= take
                last_id = batch_id

                batches[batch_id][0] = remaining

                if remaining == 0:
                    heapq.heappop(heap)

            result.append(f"{supplied} {last_id}")

    sys.stdout.write("\n".join(result))


if __name__ == "__main__":
    solve()
