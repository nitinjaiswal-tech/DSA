class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = [[]]
        for n in nums:
            res += [s + [n] for s in res]
        return res