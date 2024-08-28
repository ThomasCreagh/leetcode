# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: ListNode
        :type l2: ListNode
        :rtype: ListNode
        """

        num = 0
        i = 1
        while l1 != None or l2 != None:
            _sum = 0
            if l1 != None:
                _sum += l1.val
                l1 = l1.next
            if l2 != None:
                _sum += l2.val
                l2 = l2.next
            num += _sum * i
            i *= 10
            print(num)

        l3 = ListNode()
        l4 = ListNode()

        for i in str(num):
            l3.val = int(i)
            l4 = l3
            l3 = ListNode()
            l3.next = l4

        return l4

        
