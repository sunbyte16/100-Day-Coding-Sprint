# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import defaultdict, deque

n, K, M = map(int, input().split())
arr = list(map(int, input().split()))

freq = defaultdict(int)
min_dq = deque()
max_dq = deque()

left = 0
best_len = 0
best_start = 0
best_min = 0
best_max = 0

for right in range(n):
    x = arr[right]
    freq[x] += 1

    while min_dq and arr[min_dq[-1]] > x:
        min_dq.pop()
    min_dq.append(right)

    while max_dq and arr[max_dq[-1]] < x:
        max_dq.pop()
    max_dq.append(right)

    while (arr[max_dq[0]] - arr[min_dq[0]] > K or freq[x] > M):
        freq[arr[left]] -= 1

        if min_dq[0] == left:
            min_dq.popleft()
        if max_dq[0] == left:
            max_dq.popleft()

        left += 1

    curr_len = right - left + 1

    if curr_len > best_len:
        best_len = curr_len
        best_start = left
        best_min = arr[min_dq[0]]
        best_max = arr[max_dq[0]]

print(best_len, best_start + 1)
print(best_min, best_max)
