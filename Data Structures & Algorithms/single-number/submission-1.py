class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        check = {}

        for i in nums:
            if i in check:
                check[i] += 1
            else:
                check[i] = 1

        for num, count in check.items():
            if count == 1:
                return num