class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append((position[i], speed[i]))

        cars.sort(reverse=True)

        stk = []
        for car in cars:
            p, s = car
            time = (target - p) / s
            if not stk:
                stk.append(time)
            if time > stk[-1]:
                stk.append(time)

        return len(stk)
