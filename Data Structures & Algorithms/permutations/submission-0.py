class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        s = set()
        arr = []

        def rec(i):
            if i >= len(nums):
                res.append(arr.copy())
                return

            for num in nums:
                if num not in s:
                    arr.append(num)
                    s.add(num)
                    rec(i + 1)
                    arr.pop()
                    s.remove(num)
            
        rec(0)
        return res