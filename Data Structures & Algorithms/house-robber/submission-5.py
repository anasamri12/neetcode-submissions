class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2, prev1 = 0, 0

        for num in nums:
            maxRob = max(prev2 + num, prev1)

            prev2 = prev1
            prev1 = maxRob

        return maxRob
