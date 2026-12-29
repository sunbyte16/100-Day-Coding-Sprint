from math import gcd

def compute_result(a, b):
    return gcd(a, b)


if __name__ == '__main__':
    a, b = map(int, input().split())
    print(compute_result(a, b))
