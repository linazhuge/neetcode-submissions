# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        arr = []
        
        def rec(node, i):
            if node:
                if len(arr) <= i:
                    arr.append(node.val)
                else:
                    arr[i] = node.val
                rec(node.left, i+1)
                rec(node.right, i+1)

        rec(root, 0)
        return arr