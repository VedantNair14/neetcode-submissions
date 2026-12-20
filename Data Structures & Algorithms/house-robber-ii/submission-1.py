from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        # Edge case: If there is only 1 house, we just rob it
        if len(nums) == 1:
            return nums[0]

        # Helper function: Exact same logic as House Robber I
        def rob_linear(houses: List[int]) -> int:
            rob1 = 0
            rob2 = 0

            for money in houses:
                current_max = max(money + rob1, rob2)
                rob1 = rob2
                rob2 = current_max

            return rob2

        # Case 1: Skip the FIRST house (consider houses 1 to end)
        skip_first = rob_linear(nums[1:])

        # Case 2: Skip the LAST house (consider houses 0 to second-to-last)
        skip_last = rob_linear(nums[:-1])

        return max(skip_first, skip_last)