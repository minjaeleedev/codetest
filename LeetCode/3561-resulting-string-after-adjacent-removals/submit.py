class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for c in s:
            if not st:
                st.append(c)
            else:
                if st[-1] == "a" and c == "z" or st[-1] == "z" and c == "a":
                    st.pop()
                elif abs(ord(c) - ord(st[-1])) == 1:
                    st.pop()
                else:
                    st.append(c)

        return "".join(st)
