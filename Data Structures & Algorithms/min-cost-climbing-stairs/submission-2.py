from typing import List

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # We can start at index 0 or index 1 for free (0 cost to land on them)
        prev2 = 0  # Minimum cost to reach step i - 2
        prev1 = 0  # Minimum cost to reach step i - 1

        # Iterate up to len(cost) because "the top" is one step past the last index
        for i in range(2, len(cost) + 1):
            # Cost to reach step i either from step i-1 or step i-2
            jump_one_step = prev1 + cost[i - 1]
            jump_two_steps = prev2 + cost[i - 2]
            
            current_min = min(jump_one_step, jump_two_steps)
            
            # Shift pointers forward for the next floor
            prev2 = prev1
            prev1 = current_min

        return prev1