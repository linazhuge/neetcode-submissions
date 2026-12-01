class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        num2letter = {}
        num2letter[2] = ["a", "b", "c"]
        num2letter[3] = ["d", "e", "f"]
        num2letter[4] = ["g", "h", "i"]
        num2letter[5] = ["j", "k", "l"]
        num2letter[6] = ["m", "n", "o"]
        num2letter[7] = ["p", "q", "r", "s"]
        num2letter[8] = ["t", "u", "v"]
        num2letter[9] = ["w", "x", "y", "z"]

        res = []
        if digits == "":
            return res
        def rec(i, s):
            if i >= len(digits):
                res.append(s)
                return

            d = int(digits[i])

            for l in num2letter[d]:
                rec(i + 1, s + l)

        rec(0, "")
        return res 
