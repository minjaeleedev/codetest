class Solution:
    def secondHighest(self, s: str) -> int:
        first, second = -1, -1
        for c in s:
            if ord("0") <= ord(c) <= ord("9"):
                i = int(c)
                if first < i:
                    second = first
                    first = i
                elif second < i < first:
                    second = i

        return second
