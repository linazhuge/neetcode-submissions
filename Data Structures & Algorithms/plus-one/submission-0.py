class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        i = len(digits) - 1
        while i >= 0:
            digits[i] += 1
            if digits[i] == 10:
                digits[i] = 0
                i -= 1
            else:
                break

        if i == -1:
            return [1] + digits
        else:
            return digits