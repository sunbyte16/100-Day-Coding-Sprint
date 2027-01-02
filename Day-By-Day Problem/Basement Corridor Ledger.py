# Enter your code here. Read input from STDIN. Print output to STDOUT
import sys

def solve():
    input = sys.stdin.readline

    e = int(input())
    stack = []
    freq = {}
    distinct = 0
    result = []

    for _ in range(e):
        event = input().split()

        if event[0] == 'P':
            code = int(event[1])
            stack.append(code)

            if freq.get(code, 0) == 0:
                distinct += 1

            freq[code] = freq.get(code, 0) + 1

        else:
            if not stack:
                result.append("EMPTY")
                continue

            code = stack.pop()

            freq[code] -= 1

            if freq[code] == 0:
                distinct -= 1
                del freq[code]

            result.append(f"{code} {distinct}")

    sys.stdout.write("\n".join(result))


if __name__ == "__main__":
    solve()
