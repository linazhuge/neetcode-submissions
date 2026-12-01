class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        combinations = []
        arr = []

        def rec(i):
            if sum(arr) == target:
                combinations.append(arr.copy())
                return
            if i >= len(candidates):
                return
            if sum(arr) > target:
                return

            arr.append(candidates[i])
            rec(i + 1)
            arr.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            
            rec(i + 1)

        rec(0)
        return combinations