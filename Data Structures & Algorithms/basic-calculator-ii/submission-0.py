class Solution:
    def calculate(self, s: str) -> int:
        stk = []
        prevSign = '+'
        val = 0
        s += "+"
        for c in s:
            if c in ['+', '-', '*', '/']:
                if prevSign == '+':
                    stk.append(val)
                elif prevSign == '-':
                    stk.append(-val)
                elif prevSign == '*':
                    stk[-1] = stk[-1] * val
                else:
                    stk[-1] = int(stk[-1] / val)
                val = 0
                prevSign = c
            elif c == ' ':
                continue
            else:
                val *= 10
                val += int(c)
        
        total = 0
        for e in stk:
            total += e
        return total