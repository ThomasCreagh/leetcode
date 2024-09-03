# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):
        """
        :type head: ListNode
        :rtype: bool
        """
        d = {}
        while head is not None:
            if head.val in d:
                if head.next in d[head.val]:
                    return True
                else:
                    d[head.val].append(head.next)
            else:
                d[head.val] = [head.next]

            head = head.next
        return False
        
