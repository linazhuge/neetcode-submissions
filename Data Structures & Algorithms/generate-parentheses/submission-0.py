class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        brackets = []

        def rec(s, left, right):
            if right > left or left > n or right > n:
                return
            
            if len(s) == 2 * n:
                brackets.append(s)
            
            rec(s + "(", left + 1, right)
            rec(s + ")", left, right + 1)

        rec("", 0, 0)
        return brackets