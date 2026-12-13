class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []
        for i, c in enumerate(s):
            if i % 2 == 1:
                res.append(chr(ord(s[i - 1]) + ord(c) - ord("0")))
            else:
                res.append(c)

        return "".join(res)
