# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        def rec(node, i):
            if node is None:
                return ""
            else:
                s = str(node.val)
                s += "#" + str(i) + "|"
                s += rec(node.left, i + 1)
                s += "/" + str(i) + "#"
                s += rec(node.right, i + 1)
                return s

        return rec(root, 0)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        def rec(data, i):
            if data == "":
                return None
            else:
                searchL = "#" + str(i) + "|"
                searchR = "/" + str(i) + "#"
                sL = data.find(searchL)
                sR = data.find(searchR)
                node = TreeNode()
                node.val = int(data[0:sL])
                node.left = rec(data[sL + len(searchL) : sR], i + 1)
                node.right = rec(data[sR + len(searchR) :], i + 1)
                return node

        return rec(data, 0)
                

