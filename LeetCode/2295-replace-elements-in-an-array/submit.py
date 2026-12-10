class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        ht = {n: i for i, n in enumerate(nums)}

        for cur, new in operations:
            idx = ht[cur]
            nums[idx] = new
            ht[new] = idx

        return nums
