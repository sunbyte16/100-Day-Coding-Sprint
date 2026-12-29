class TrieNode:
    def __init__(self):
        self.children = {}
        self.eras = {}


def solve():
    import sys
    input = sys.stdin.readline

    q = int(input())
    root = TrieNode()
    results = []

    for _ in range(q):
        parts = input().split()

        operation = parts[0]
        code = parts[1]
        era = int(parts[2])

        node = root

        if operation == "ADD":
            for ch in code:
                if ch not in node.children:
                    node.children[ch] = TrieNode()

                node = node.children[ch]
                node.eras[era] = node.eras.get(era, 0) + 1

        else:
            for ch in code:
                if ch not in node.children:
                    node = None
                    break

                node = node.children[ch]

            if node is None:
                results.append("0")
            else:
                results.append(str(node.eras.get(era, 0)))

    sys.stdout.write("\n".join(results))


if __name__ == "__main__":
    solve()
