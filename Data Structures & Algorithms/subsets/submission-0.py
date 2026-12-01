class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        sets = []
        arr = []

        def rec(i):
            if i >= len(nums):
                sets.append(arr.copy())
                return
            
            rec(i + 1)
            arr.append(nums[i])
            rec(i + 1)
            arr.pop()

        rec(0)
        return sets