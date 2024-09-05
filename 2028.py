class Solution:
    def missingRolls(self, rolls: List[int], mean: int, n: int) -> List[int]:
        amount = ((len(rolls)+n)*mean) - sum(rolls) 
        if amount < n or amount > 6*n:
            return []
        average_num_in_list = amount//n
        the_list = [average_num_in_list for i in range(n)]
        amount_left = amount - (average_num_in_list*n)
        for i in range(amount_left):
            the_list[i%n] += 1
        return the_list


