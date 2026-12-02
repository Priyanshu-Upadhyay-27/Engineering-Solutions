class Node:
    def __init__(self, val):
        self.val =  val
        self.ptr = None

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n1.ptr = n2
n2.ptr = n3

def print_LL(head):
    curr = head
    while curr is not None:
        print(curr.val, end = " ")
        curr = curr.ptr
    print()
print_LL(n1)

def reverse_LL(head):
    curr = head 
    prev = None 
    nxt = None
    while curr is not None:
        nxt = curr.ptr   
        curr.ptr = prev 
        prev = curr 
        curr = nxt 
    return prev

n1 = reverse_LL(n1)

print_LL(n1)