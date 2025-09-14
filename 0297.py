# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
from collections import deque

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """
        q = deque([root])
        serialized = list()

        while q:
            node = q.popleft()
            if node:
                q.append(node.left)
                q.append(node.right)
                serialized.append(str(node.val))
            else:
                serialized.append("null")

        print(",".join(serialized))
        return ",".join(serialized)
        

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        if data == "null":
            return None
        node_vals = data.split(",")
        root = TreeNode(node_vals[0])
        q = deque([root])
        i = 1
        while q:
            for _ in range(len(q)):
                node = q.popleft()
                if node:
                    left = TreeNode(int(node_vals[i])) if node_vals[i] != "null" else None
                    i += 1
                    right = TreeNode(int(node_vals[i])) if node_vals[i] != "null" else None
                    i += 1
                    node.left = left
                    node.right = right
                    q.append(left)
                    q.append(right)

        return root
        

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))
