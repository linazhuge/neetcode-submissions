class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        sets = []
        arr = []

        def rec(i):
            if i >= len(nums):
                sets.append(arr.copy())
                return

            arr.append(nums[i])
            rec(i + 1)
            arr.pop()

            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            
            rec(i + 1)

        rec(0)
        return sets