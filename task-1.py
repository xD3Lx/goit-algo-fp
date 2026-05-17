class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def print_list(self):
        result = ""
        current = self.head
        while current:
          result += str(current.data)
          result += " -> "
          current = current.next
        result += "end"
        print(result)

    # ---------- reverse list ----------

    def reverse_list(self):
       previous = None
       current = self.head

       while current is not None:
          next_node = current.next
          current.next = previous
          previous = current
          current = next_node

       self.head = previous


    # ---------- merge sort ----------

    def _split(self, head):
        if head is None or head.next is None:
            return head, None

        slow = head
        fast = head.next
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        right_head = slow.next
        slow.next = None
        return head, right_head

    def _merge(self, left, right):
        dummy = Node()
        tail = dummy

        while left is not None and right is not None:
            if left.data <= right.data:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next

        tail.next = left if left is not None else right
        return dummy.next

    def _merge_sort(self, head):
        """Recursive merge sort over a chain of nodes; returns the new head."""
        if head is None or head.next is None:
            return head

        left_head, right_head = self._split(head)
        left_sorted = self._merge_sort(left_head)
        right_sorted = self._merge_sort(right_head)
        return self._merge(left_sorted, right_sorted)

    def merge_sort(self):
        """
        Sort the linked list in ascending order using merge sort.

        Time:  O(n log n) — log n levels, O(n) work per level.
        Space: O(log n)   — recursion depth only, no auxiliary arrays.
        """
        self.head = self._merge_sort(self.head)

def merge_two_lists(list1, list2) -> LinkedList:
    dummy = Node()
    tail = dummy
    left = list1.head
    right = list2.head

    while left is not None and right is not None:
        if left.data <= right.data:
            tail.next = left
            left = left.next
        else:
            tail.next = right
            right = right.next
        tail = tail.next

    tail.next = left if left is not None else right

    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list

if __name__ == '__main__':

    llist = LinkedList()

    # Вставляємо вузли в початок
    llist.insert_at_beginning(100)
    llist.insert_at_beginning(10)
    llist.insert_at_beginning(20)

    # Вставляємо вузли в кінець
    llist.insert_at_end(3)
    llist.insert_at_end(25)

    # Друк зв'язного списку
    print("Initial list:")
    llist.print_list()

    print("-----Reverse list-----")
    print("Reversed list:")
    llist.reverse_list()
    llist.print_list()

    print("-----Merge sort-----")
    print("Sorted list:")
    llist.merge_sort()
    llist.print_list()

    llist2 = LinkedList()

    # Вставляємо вузли в початок
    llist2.insert_at_beginning(75)
    llist2.insert_at_beginning(50)
    llist2.insert_at_beginning(12)
    llist2.insert_at_beginning(1)

    print("-----Merging two sorted lists-----")
    print("First sorted list:")
    llist.print_list()

    print("Second sorted list:")
    llist2.print_list()

    print("Merged list:")
    llist_merged = merge_two_lists(llist, llist2)
    llist_merged.print_list()