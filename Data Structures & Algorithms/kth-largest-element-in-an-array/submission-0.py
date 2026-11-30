class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        pq = []
        for num in nums:
            heapq.heappush(pq, -num)

        for i in range(k):
            val = heapq.heappop(pq)

        return -val