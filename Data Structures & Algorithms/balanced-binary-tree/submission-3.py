# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        isBalancedBool = True
        if root is None:
            return isBalancedBool
        def height(node):
            nonlocal isBalancedBool
            if node is None:
                return 0
            left = height(node.left)
            right = height(node.right)
            if abs(left-right) > 1:
                isBalancedBool = False
            return max(left, right) + 1
        height(root)
        return isBalancedBool
        
        