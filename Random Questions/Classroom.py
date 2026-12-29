def user_logic(n, seat_preferences):
    parent = list(range(n + 2))

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    result = []

    for seat in seat_preferences:
        pos = find(seat)

        # Wrap around to the first seat
        if pos == n + 1:
            pos = find(1)

        # Record the seat assigned to this student
        result.append(pos)

        # Mark this seat as occupied
        parent[pos] = find(pos + 1)

    return result


def main():
    import sys
    data = list(map(int, sys.stdin.read().split()))

    n = data[0]
    seat_preferences = data[1:n + 1]

    final_seating = user_logic(n, seat_preferences)
    print(" ".join(map(str, final_seating)))


if __name__ == "__main__":
    main()
