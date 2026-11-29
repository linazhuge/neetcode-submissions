# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        node = head
        newHead = ListNode(0)
        prevNode = newHead
        stk = deque()
        while node:
            stk.append(node)
            node = node.next
            if len(stk) == k:
                while stk:
                    stkNode = stk.pop()
                    prevNode.next = stkNode
                    prevNode = stkNode

        if stk:
            prevNode.next = stk.popleft()
        else:
            prevNode.next = None

        return newHead.next
        


