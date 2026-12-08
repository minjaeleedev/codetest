from math import inf


class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i, num in enumerate(nums):
            prefix[i + 1] = prefix[i] + num

        res = 0
        min_avg = inf
        for i in range(n):
            head = prefix[i + 1] // (i + 1)
            tail = (prefix[n] - prefix[i + 1]) // (n - i - 1) if i < n - 1 else 0
            if min_avg > abs(head - tail):
                res = i
                min_avg = abs(head - tail)

        return res
