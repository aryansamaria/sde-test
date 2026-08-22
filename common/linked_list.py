class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_linked_list(values):
    """Convert a Python list into a linked list, return the head node."""
    dummy = ListNode()
    current = dummy
    for v in values:
        current.next = ListNode(v)
        current = current.next
    return dummy.next


def linked_list_to_list(head):
    """Convert a linked list back into a Python list."""
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values
