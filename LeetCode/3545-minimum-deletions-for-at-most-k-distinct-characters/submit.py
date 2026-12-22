from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = list(Counter(s).items())
        if len(freq) <= k:
            return 0

        freq.sort(key=lambda x: x[1])
        res = 0
        for i in range(len(freq) - k):
            res += freq[i][1]

        return res
