# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
    
        def rec(node):
            if node is None:
                return 0, -1001
            leftP, leftM = rec(node.left)
            rightP, rightM = rec(node.right)

            maxP = node.val
            maxP = max(maxP, node.val + leftP)
            maxP = max(maxP, node.val + rightP)

            maxVal = node.val
            if leftP > 0:
                maxVal += leftP
            if rightP > 0:
                maxVal += rightP
            maxVal = max(maxVal, leftM, rightM)

            return maxP, maxVal

        return rec(root)[1]
