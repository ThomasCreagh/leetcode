# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def splitListToParts(self, head, k):
        """
        :type head: ListNode
        :type k: int
        :rtype: List[ListNode]
        """
        hashmap = dict()
        node = head
        index = 0
        while node is not None:
            hashmap[index] = node
            node = node.next
            index += 1
        partition = max(1, (index+1)//k)
        # addition = 1 if index >= k and index % partition != 0 else 0
        addition = max(0, -((partition*k)-index))
        print(addition)
        print(index)
        print(partition)
        array = [head]
        for i in range(addition+partition-1,max(k, index)-1,partition):
            if i+1 in hashmap:
                array.append(hashmap[i+1])
                hashmap[i].next = None
            else:
                array.append(None)

        return array
        
        
