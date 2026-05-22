# Завдання 1
# Робота з однозв'язним списком


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # додавання нового елемента в кінець списку
    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    # виведення списку у звичайний Python list
    def to_list(self):
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result


# реверсування списку
def reverse_list(head):
    previous = None
    current = head

    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous


# об'єднання двох відсортованих списків
def merge_sorted_lists(left, right):
    dummy = Node(0)
    current = dummy

    while left is not None and right is not None:
        if left.data <= right.data:
            current.next = left
            left = left.next
        else:
            current.next = right
            right = right.next

        current = current.next

    if left is not None:
        current.next = left

    if right is not None:
        current.next = right

    return dummy.next


# поділ списку на дві частини для сортування злиттям
def split_list(head):
    if head is None or head.next is None:
        return head, None

    slow = head
    fast = head.next

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

    middle = slow.next
    slow.next = None

    return head, middle


# сортування однозв'язного списку
def merge_sort(head):
    if head is None or head.next is None:
        return head

    left, right = split_list(head)

    left = merge_sort(left)
    right = merge_sort(right)

    return merge_sorted_lists(left, right)


# проста функція для друку списку
def print_linked_list(head):
    values = []
    current = head

    while current is not None:
        values.append(str(current.data))
        current = current.next

    print(" -> ".join(values))


if __name__ == "__main__":
    print("Task 1. Однозв'язний список")

    linked_list = LinkedList()

    for value in [4, 2, 1, 5, 3]:
        linked_list.append(value)

    print("Початковий список:")
    print_linked_list(linked_list.head)

    linked_list.head = reverse_list(linked_list.head)

    print("Після реверсу:")
    print_linked_list(linked_list.head)

    linked_list.head = merge_sort(linked_list.head)

    print("Після сортування:")
    print_linked_list(linked_list.head)

    first_list = LinkedList()
    second_list = LinkedList()

    for value in [1, 3, 5]:
        first_list.append(value)

    for value in [2, 4, 6]:
        second_list.append(value)

    merged_head = merge_sorted_lists(first_list.head, second_list.head)

    print("Об'єднання двох відсортованих списків:")
    print_linked_list(merged_head)