  from math import gcd
from functools import reduce

def user_logic(n, balls):
    return reduce(gcd, balls)


def main():
    import sys
    data = list(map(int, sys.stdin.read().split()))

    n = data[0]
    balls = data[1:n + 1]

    result = user_logic(n, balls)
    print(result)


if __name__ == "__main__":
    main()
