class Solution:
    def jump(self, nums: List[int]) -> int:
        currEnd = 0
        nextEnd = 0
        numJumps = 0
        for i in range(len(nums)):
            if i > currEnd:
                numJumps += 1
                currEnd = nextEnd
            nextEnd = max(nextEnd, nums[i] + i)
        
        return numJumps