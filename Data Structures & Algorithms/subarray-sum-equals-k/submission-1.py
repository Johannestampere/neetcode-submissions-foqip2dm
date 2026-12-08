class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = {0 : 1}
        curSum = 0
        count = 0

        for num in nums:
            curSum += num
            count += prefix.get(curSum - k, 0)
            prefix[curSum] = prefix.get(curSum, 0) + 1

        return count