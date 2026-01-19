left=[1, 3, 6, 7, 10]
right=[2, 4, 5, 8, 9, 9, 11]

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def build_linked_list(values):
    head = None
    tail = None

    for v in values:
        node = Node(v)
        if head is None:
            head = node
            tail = node
        else:
            tail.next = node
            tail = node

    return head

llleft_for_reverse=build_linked_list(left)
llleft_for_merge=build_linked_list(left)
llright=build_linked_list(right)


def reverse (left):
    prev=None
    curr=left
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
    return prev



def merge_two (left, right ):
    merged_head = None
    tail = None
    head1=left
    head2=right
    while head1 is not None and head2 is not None:
        if head1.data<=head2.data:
            next1=head1.next
            if merged_head is None:
                merged_head = head1
                tail = head1
            else:
                tail.next =head1
                tail =head1
            head1=next1
        else:
            next2=head2.next
            if merged_head is None:
                merged_head = head2
                tail = head2
            else:
                tail.next =head2
                tail =head2 
            head2=next2        

    if merged_head is None:
        return head1 if head1 is not None else head2
    tail.next = head1 if head1 is not None else head2
    return merged_head

def print_linked_list(head):
    cur = head
    while cur:
        print(cur.data, end=" -> ")
        cur = cur.next
    print("None")

print
reversed_list=reverse(llleft_for_reverse)
merged_lists=merge_two(llleft_for_merge, llright)
reversed_answr=print_linked_list(reversed_list)
merged_answr=print_linked_list(merged_lists)
print(reversed_answr)
print(merged_answr)


