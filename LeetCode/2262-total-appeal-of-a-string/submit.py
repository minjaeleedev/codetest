class Solution:
    def appealSum(self, s: str) -> int:
        dp = [0] * (len(s) + 1)
        dp[0] = 1
        last = [-1] * 26
        for i in range(len(s)):
            ch = ord(s[i]) - ord("a")
            dp[i] = 1
            if last[ch] == -1:
                dp[i] += dp[i - 1] + i
            else:
                dp[i] += dp[i - 1] + i - last[ch] - 1

            last[ch] = i

        return sum(dp)
