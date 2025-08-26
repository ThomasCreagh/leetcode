class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        max_fruit = 0
        i = 0
        changed_i = 0
        current_count = 0
        last_fruits = []
        while i < len(fruits):
            print(
                max_fruit,
                i,
                changed_i,
                current_count,
                last_fruits
            )
            if fruits[i] not in last_fruits:
                last_fruits.append(fruits[i])
                if len(last_fruits) > 2:
                    i = changed_i
                    last_fruit = fruits[i]
                    max_fruit = max(max_fruit, current_count)
                    current_count = 0
                    last_fruits = []
                else:
                    current_count += 1
                    i += 1
                    
                print("changed at", i)
                changed_i = i-1
            else:
                current_count += 1
                i += 1
        max_fruit = max(max_fruit, current_count)
        
        return max_fruit
                
