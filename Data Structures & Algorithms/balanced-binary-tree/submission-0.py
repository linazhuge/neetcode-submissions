# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.height(root)[1]
        
    def height(self, root):
        if root is None:
            return 0, True
        hL, bL = self.height(root.left)
        hR, bR = self.height(root.right)
        return max(hL, hR) + 1, bL and bR and abs(hL-hR) <= 1
