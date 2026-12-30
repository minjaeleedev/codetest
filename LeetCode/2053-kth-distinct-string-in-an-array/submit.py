from collections import Counter


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        fr = Counter(arr)
        cur = 0
        for s in arr:
            if s not in fr:
                continue

            if fr[s] >= 2:
                continue

            cur += 1
            if cur == k:
                return s

        return ""
