class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        for word in words:
            j = 0
            while i < len(s) and j < len(word):
                if word[j] != s[i]:
                    return False

                i += 1
                j += 1

            if i == len(s):
                if j < len(word):
                    return False
                break

        return i == len(s)
