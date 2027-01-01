class Solution:
    def maxProduct(self, nums):
        max_ending = nums[0]
        min_ending = nums[0]
        result = nums[0]

        for num in nums[1:]:
            if num < 0:
                max_ending, min_ending = min_ending, max_ending

            max_ending = max(num, max_ending * num)
            min_ending = min(num, min_ending * num)
            result = max(result, max_ending)

        return result