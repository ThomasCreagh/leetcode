# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def modifiedList(
        self, nums: List[int], head: Optional[ListNode]
    ) -> Optional[ListNode]:
        if not head:
            return None
        while head.val in nums:
            # print("faze",head)
            head = head.next
            if head.next is None:
                return head
        # print()
        top = head
        pre = head
        # print("head", head)
        safe_list = []
        while top.next is not None:
            # print(can_list)
            # print("head", head)
            # print("top", top)
            top = top.next
            if top.val in safe_list or top.val not in nums:
                pre.next = top
                pre = top
                if top.val not in safe_list:
                    safe_list.append(top.val)
            # else:
            # else:
        if top.val in nums:
            # print(top.val)
            pre.next = None
        # print("head", head)
        return head

