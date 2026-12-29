def numOfWays(n):
    MOD = 10**9 + 7

    def multiply(A, B):
        return [
            [
                (A[0][0] * B[0][0] + A[0][1] * B[1][0]) % MOD,
                (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % MOD
            ],
            [
                (A[1][0] * B[0][0] + A[1][1] * B[1][0]) % MOD,
                (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % MOD
            ]
        ]

    def matrix_power(matrix, power):
        result = [[1, 0], [0, 1]]

        while power > 0:
            if power % 2 == 1:
                result = multiply(result, matrix)

            matrix = multiply(matrix, matrix)
            power //= 2

        return result

    if n == 1:
        return 12

    matrix = [[3, 2], [2, 2]]
    result = matrix_power(matrix, n - 1)

    a = (result[0][0] * 6 + result[0][1] * 6) % MOD
    b = (result[1][0] * 6 + result[1][1] * 6) % MOD

    return (a + b) % MOD


def main():
    import sys
    n = int(sys.stdin.read().strip())
    print(numOfWays(n))


if __name__ == "__main__":
    main()
