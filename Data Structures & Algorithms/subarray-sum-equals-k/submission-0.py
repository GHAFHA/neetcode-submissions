class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        frequencies = {0: 1}
        total = 0
        count = 0

        for num in nums:
            total += num
            count += frequencies.get(total - k, 0)
            frequencies[total] = frequencies.get(total, 0) + 1

        return count