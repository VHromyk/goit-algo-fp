class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = node

    def __str__(self):
        parts = []
        current = self.head
        while current:
            parts.append(str(current.data))
            current = current.next
        return " -> ".join(parts) if parts else "порожній"


def reverse_linked_list(head):
    # Змінюємо напрямок посилань між вузлами за один прохід — O(n)
    prev = None
    current = head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev


def _get_middle(head):
    # Алгоритм «повільний і швидкий» покажчики для знаходження середини списку
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def merge_two_sorted(l1, l2):
    """Об'єднує два відсортовані списки в один відсортований."""
    dummy = Node(0)
    current = dummy
    while l1 and l2:
        if l1.data <= l2.data:
            current.next, l1 = l1, l1.next
        else:
            current.next, l2 = l2, l2.next
        current = current.next
    current.next = l1 or l2
    return dummy.next


def merge_sort(head):
    """Сортування злиттям для однозв'язного списку — O(n log n)."""
    if not head or not head.next:
        return head
    mid = _get_middle(head)
    second_half = mid.next
    mid.next = None
    left = merge_sort(head)
    right = merge_sort(second_half)
    return merge_two_sorted(left, right)


def run_task1():
    print("=== Завдання 1: Однозв'язний список ===\n")

    # Реверсування
    ll = LinkedList()
    for x in [1, 2, 3, 4, 5]:
        ll.append(x)
    print(f"Оригінал:         {ll}")
    ll.head = reverse_linked_list(ll.head)
    print(f"Після реверсу:    {ll}")

    # Сортування злиттям
    ll2 = LinkedList()
    for x in [4, 2, 7, 1, 9, 3, 6]:
        ll2.append(x)
    print(f"\nДо сортування:    {ll2}")
    ll2.head = merge_sort(ll2.head)
    print(f"Після сортування: {ll2}")

    # Об'єднання двох відсортованих списків
    l1, l2 = LinkedList(), LinkedList()
    for x in [1, 3, 5, 7]:
        l1.append(x)
    for x in [2, 4, 6, 8]:
        l2.append(x)
    print(f"\nСписок 1:         {l1}")
    print(f"Список 2:         {l2}")
    merged = LinkedList()
    merged.head = merge_two_sorted(l1.head, l2.head)
    print(f"Об'єднаний:       {merged}")
