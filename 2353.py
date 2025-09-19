from collections import defaultdict 
import heapq
class FoodRatings:

    def __init__(self, foods: List[str], cuisines: List[str], ratings: List[int]):
        self.cuisines = {}
        self.food_bank = defaultdict(int)
        for i in range(len(foods)):
            self.food_bank[foods[i]] = (ratings[i], cuisines[i])
            if cuisines[i] in self.cuisines:
                heapq.heappush(self.cuisines[cuisines[i]], (-ratings[i], foods[i]))
            else:
                self.cuisines[cuisines[i]] = [(-ratings[i], foods[i])]

    def changeRating(self, food: str, newRating: int) -> None:
        current_food = self.food_bank[food]
        heapq.heappush(self.cuisines[current_food[1]], (-newRating, food))
        self.food_bank[food] = (newRating, current_food[1])

    def highestRated(self, cuisine: str) -> str:
        while self.cuisines[cuisine]:
            top = self.cuisines[cuisine][0]
            if top[1] in self.food_bank and self.food_bank[top[1]] == (-top[0], cuisine):
                return top[1]
            else:
                heapq.heappop(self.cuisines[cuisine])

        


# Your FoodRatings object will be instantiated and called as such:
# obj = FoodRatings(foods, cuisines, ratings)
# obj.changeRating(food,newRating)
# param_2 = obj.highestRated(cuisine)
