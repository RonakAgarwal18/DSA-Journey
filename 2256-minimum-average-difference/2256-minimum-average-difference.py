class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        best_diff = float("inf")
        best_index = 0

        for i, value in enumerate(nums):
            left_sum += value
            left_avg = left_sum // (i + 1)

            right_count = n - i - 1
            right_avg = 0
            if right_count > 0:
                right_avg = (total - left_sum) // right_count

            diff = abs(left_avg - right_avg)
            if diff < best_diff:
                best_diff = diff
                best_index = i

        return best_index