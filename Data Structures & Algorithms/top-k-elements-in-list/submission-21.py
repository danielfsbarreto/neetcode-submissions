import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        most_frequent = []
        heapq.heapify_max(most_frequent)
        
        counter = defaultdict(int)
        for num in nums: counter[num] += 1

        for number, occurrences in counter.items():
            heapq.heappush_max(most_frequent, (occurrences, number))

        result = []
        for i in range(k):
            _, number = heapq.heappop_max(most_frequent)
            result.append(number)

        return result
            
        

        