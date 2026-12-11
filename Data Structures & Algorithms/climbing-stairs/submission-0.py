class Solution:
    def climbStairs(self, n: int) -> int:
        # Base cases: 1 step has 1 way; 2 steps have 2 ways
        if n <= 2:
            return n

        # Track the number of ways to reach the previous two steps
        one_step_before = 2  # Ways to reach step 2
        two_steps_before = 1  # Ways to reach step 1

        # Calculate ways from step 3 up to step n
        for _ in range(3, n + 1):
            current_ways = one_step_before + two_steps_before
            
            # Shift variables forward for the next step
            two_steps_before = one_step_before
            one_step_before = current_ways

        return one_step_before