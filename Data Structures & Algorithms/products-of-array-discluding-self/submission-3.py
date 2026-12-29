class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        Larr = [1] * len(nums)
        for i in range(1, len(nums)):
            Larr[i] = Larr[i - 1] * nums[i - 1]

        Rarr = [1] * len(nums)
        for i in range(len(nums) - 2, -1, -1):
            Rarr[i] = Rarr[i + 1] * nums[i + 1]

        res = [1] * len(nums)
        for i in range(len(nums)):
            res[i] = Larr[i] * Rarr[i]

        return res