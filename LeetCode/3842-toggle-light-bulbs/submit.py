from collections import Counter


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = Counter(bulbs)
        return [n for n in range(1, 101) if n in freq and freq[n] % 2 == 1]
