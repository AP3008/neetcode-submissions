# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # we start appending to the stack when we find, left and then stop appending once we are at right. Then we point the prev value, which starts as dummy = Node and dummy.next = head. Now that we have the remaining list items we can just pop the element it has to point to off the stack. 
        stack = []
        a = 0
        dummy = ListNode()
        dummy.next = head
        res = dummy
        while a != left-1: 
            dummy = dummy.next 
            a+=1 
        
        # dummy is at the node before left node 1 indexed. 
        # we want to keep dummy here because this is where we have to add our node from.

        # We want to now push all of the nodes until we reach right. so we 
        findR = dummy.next 
        while a < right:
            stack.append(findR)
            findR = findR.next 
            a+=1 
        # We have now found the nodes we need to reverse. 
        # This is what we do so we can link the following odes 
        # Now we need to pop the elements off the stack from and connect them from dummy. Which we are returning dummy.next  
        curr = dummy 
        while stack:
            curr.next = stack.pop() 
            curr = curr.next 
        # hook up the reversed list to the rest of the list. 
        curr.next = findR
        return res.next 


        