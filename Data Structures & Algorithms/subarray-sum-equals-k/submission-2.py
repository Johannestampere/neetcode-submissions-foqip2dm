class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hsh = defaultdict(int) # prefix sum -> count
        hsh[0] = 1
        prefix = 0
        count = 0

        for i in range(len(nums)):
            prefix += nums[i]
            count += hsh[prefix - k]
            hsh[prefix] += 1

        return count