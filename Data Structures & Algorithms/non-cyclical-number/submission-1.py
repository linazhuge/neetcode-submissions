class Solution:
    def isHappy(self, n: int) -> bool:
        s = set()
        while n != 1:
            if n in s:
                return False
            s.add(n)
            x = 0
            while n != 0:
                x += (n % 10) ** 2
                n = n // 10
            n = x

        return True