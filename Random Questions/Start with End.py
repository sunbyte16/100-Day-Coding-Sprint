
class Node:
    def __init__(self, x):
        self.val = x
        self.next = None


def build_linked_list(size, elements):
    if size == 0:
        return None

    head = Node(elements[0])
    tail = head

    for i in range(1, size):
        tail.next = Node(elements[i])
        tail = tail.next

    return head


def pair_sum(head):
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    prev = None
    curr = slow

    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    maximum = float('-inf')
    first = head
    second = prev

    while second:
        maximum = max(maximum, first.val + second.val)
        first = first.next
        second = second.next

    return maximum


def main():
    import sys
    data = list(map(int, sys.stdin.read().split()))

    n = data[0]
    elements = data[1:n + 1]

    head = build_linked_list(n, elements)
    print(pair_sum(head))


if __name__ == "__main__":
    main()
