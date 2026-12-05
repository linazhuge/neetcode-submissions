class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        aMet = False
        bMet = False
        cMet = False

        for triplet in triplets:
            a, b, c = triplet
            if a > target[0] or b > target[1] or c > target[2]:
                continue
            if a == target[0]:
                aMet = True
            if b == target[1]:
                bMet = True
            if c == target[2]:
                cMet = True

        return aMet and bMet and cMet