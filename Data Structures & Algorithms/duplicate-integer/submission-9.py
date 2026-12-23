from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counter = defaultdict(int)
        for num in nums: counter[num] += 1

        for k, v in counter.items():
            if v > 1: return True
        return False