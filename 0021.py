# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        head = list1
        previous = None 
        
        while list1 is not None or list2 is not None:
            if (list1 is not None and list2 is not None) and list1.val > list2.val:
                if previous:
                    previous.next = list2
                else:
                    head = list2
                previous = list2
                temp = list2.next
                list2.next = list1
                list2 = temp
            elif (list1 is not None and list2 is not None) and  list2.val >= list1.val:
                previous = list1
                list1 = list1.next
            elif list1 is None:
                if previous:
                    previous.next = list2
                else:
                    head = list2
                break
            elif list2 is None:
                break
        return head

        
