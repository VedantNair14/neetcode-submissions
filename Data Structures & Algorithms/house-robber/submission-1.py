from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        # rob1 = max money we could rob up to the house 2 doors ago (i - 2)
        # rob2 = max money we could rob up to the previous house (i - 1)
        rob1 = 0
        rob2 = 0

        for money in nums:
            # Choice 1: Rob this house + best total from 2 houses ago (rob1)
            # Choice 2: Skip this house + keep best total from the previous house (rob2)
            current_max = max(money + rob1, rob2)
            
            # Shift our two-house window forward
            rob1 = rob2
            rob2 = current_max

        return rob2 