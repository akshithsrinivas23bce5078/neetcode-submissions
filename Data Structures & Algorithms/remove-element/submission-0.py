from collections import Counter
from typing import List

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        counts = Counter(nums)

        if val in counts:
            del counts[val]
        
        k = 0
        for num,freq in counts.items():
            for _ in range(freq):
                nums[k] = num
                k += 1
        return k