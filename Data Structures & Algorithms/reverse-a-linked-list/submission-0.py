# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return 
        current = head
        previous = None
        counter = 0 
        while True:             
            initial_next = current.next
            current.next = previous
            previous = current

            if not initial_next:
                break
            current = initial_next 
            counter += 1
            # print(counter, current.val)

        print('current', current.next)
        return current