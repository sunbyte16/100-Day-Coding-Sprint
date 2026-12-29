
from collections import deque, defaultdict
import sys

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))

    n, K, M = data[0], data[1], data[2]

    min_deque = deque()
    max_deque = deque()
    freq = defaultdict(int)

    left = 0
    distinct = 0

    best_length = 0
    best_start = 0
    best_end = 0

    for right in range(n):
        moisture = data[3 + 2 * right]
        variety = data[4 + 2 * right]

        # Maintain increasing deque for minimum
        while min_deque and data[3 + 2 * min_deque[-1]] > moisture:
            min_deque.pop()
        min_deque.append(right)

        # Maintain decreasing deque for maximum
        while max_deque and data[3 + 2 * max_deque[-1]] < moisture:
            max_deque.pop()
        max_deque.append(right)

        # Update variety frequencies
        if freq[variety] == 0:
            distinct += 1
        freq[variety] += 1

        # Shrink window until both conditions are satisfied
        while (data[3 + 2 * max_deque[0]] -
               data[3 + 2 * min_deque[0]] > K
               or distinct > M):

            old_variety = data[4 + 2 * left]
            freq[old_variety] -= 1

            if freq[old_variety] == 0:
                distinct -= 1

            if min_deque[0] == left:
                min_deque.popleft()

            if max_deque[0] == left:
                max_deque.popleft()

            left += 1

        current_length = right - left + 1

        # Update only for a strictly longer window.
        # This preserves the earliest starting day in a tie.
        if current_length > best_length:
            best_length = current_length
            best_start = left + 1
            best_end = right + 1

    print(
        f"Longest stretch: {best_length} days, "
        f"from day {best_start} to day {best_end}"
    )


if __name__ == "__main__":
    solve()
