# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def minDepth(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        if root == None:
            return 0

        def get_vals(left, right, depth):
            depth += 1
            if left is None and right is None:
                return depth
            elif left is None:
                return get_vals(right.left, right.right, depth)
            elif right is None:
                return get_vals(left.left, left.right, depth)
            else:
                return min(
                    get_vals(left.left, left.right, depth),
                    get_vals(right.left, right.right, depth)
                )


        result = get_vals(root.left, root.right, 0)
        return result


# I thought it took a list lol
        # size = 1
        # depth = 0
        # index = 0

        # while index < len(root):
        #     generation = root[index:index+size]
        #     previous_was_none = False
        #     index += size
        #     for node in generation:
        #         if node == None:
        #             if previous_was_none:
        #                 return depth
        #             else:
        #                 size -= 1
        #                 previous_was_none = True
        #         else:
        #             previous_was_none = False
        #     size *= 2
        #     depth += 1
        # return depth
        
