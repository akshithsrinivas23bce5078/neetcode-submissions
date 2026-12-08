from collections import Counter
class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        counts = Counter(nums)
        res = [num for num in range(1, len(nums) + 1) if counts[num] == 0]
        return res