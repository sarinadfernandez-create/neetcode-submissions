# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if root is None:
            return 0
        count = 0
        def record(node, maxOfPath):
            if node:
                nonlocal count
                if node.val >= maxOfPath:
                    count+=1
                #print("node value", str(node.val), "max of path: ",str(maxOfPath),"count", str(count))
                left = record(node.left, max(maxOfPath,node.val))
                right = record(node.right, max(maxOfPath,node.val))
        
        record(root, root.val)
        return count
        