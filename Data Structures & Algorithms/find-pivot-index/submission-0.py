from collections import Counter
class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        sums = Counter(left = 0, right = sum(nums))
        for i, num in enumerate(nums):
            sums['right'] -= num

            if sums['left'] == sums['right']:
                return i
            
            sums['left'] += num

        return -1