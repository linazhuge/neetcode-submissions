class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}
        def rec(i, sum):
            if i == len(nums):
                if sum == target:
                    return 1

                return 0
            if (i, sum) in memo:
                return memo[(i, sum)]
            memo[(i, sum)] = rec(i + 1, sum - nums[i]) + rec(i + 1, sum + nums[i])
            return memo[(i, sum)]
        return rec(0, 0)