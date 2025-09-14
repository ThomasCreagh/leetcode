from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_list = [(x[1], x[0]) for x in Counter(nums).items()]
        heap = count_list[:k]
        heapq.heapify(heap)
        for val, key in count_list[k:]:
            if heap[0][0] < val:
                heapq.heappop(heap)
                heapq.heappush(heap, (val, key))

        return [heapq.heappop(heap)[1] for _ in range(k)]

