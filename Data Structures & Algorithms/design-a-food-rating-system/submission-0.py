from collections import defaultdict

class FoodRatings:

    def __init__(self, foods: list[str], cuisines: list[str], ratings: list[int]):
        self.ratings = {}
        # map from cuisine -> heap
        self.highestRating = defaultdict(list)

        for i in range(len(foods)):
            self.ratings[foods[i]] = [ratings[i], cuisines[i]]
            heapq.heappush(self.highestRating[cuisines[i]], [-ratings[i], foods[i]])

    def changeRating(self, food: str, newRating: int) -> None:
        self.ratings[food][0] = newRating
        cuisine = self.ratings[food][1]
        heapq.heappush(self.highestRating[cuisine], [-newRating, food])

    def highestRated(self, cuisine: str) -> str:
        lst = self.highestRating[cuisine]
        while lst:
            rating, food = lst[0]
            if self.ratings[food][0] == -rating:
                return food
            heapq.heappop(lst)
    


# Your FoodRatings object will be instantiated and called as such:
# obj = FoodRatings(foods, cuisines, ratings)
# obj.changeRating(food,newRating)
# param_2 = obj.highestRated(cuisine)