# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None:
            return
        saved_head = head
        last_n = head
        head = head.next
        while head:
            if head.val != last_n.val:
                last_n.next = head
                last_n = head
            head = head.next
        last_n.next = head
        return saved_head
            
        
