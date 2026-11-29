# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        pq = []
        for lst in lists:
            node = lst
            while node:
                heapq.heappush(pq, node.val)
                node = node.next

        head = ListNode(0)
        node = head
        while pq:
            newNode = ListNode(heapq.heappop(pq))
            node.next = newNode
            node = newNode


        return head.next