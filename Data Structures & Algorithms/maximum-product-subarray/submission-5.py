class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)
        maxCur, minCur = 1, 1

        for n in nums:
            if n == 0:
                maxCur, minCur = 1, 1
                continue

            tmp = maxCur * n
            maxCur = max(maxCur * n, minCur * n, n)
            minCur = min(tmp, minCur * n, n)

            res = max(res, maxCur)

        return res