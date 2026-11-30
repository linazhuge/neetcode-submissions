# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def rec(node, maxVal):
            if node is None:
                return 0
            count = 0
            if node.val >= maxVal:
                count += 1
            count +=  rec(node.left, max(maxVal, node.val))
            count += rec(node.right, max(maxVal, node.val))
            return count


        return rec(root, -101)