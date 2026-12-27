class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        st = []
        for i in range(len(s)):
            c = s[i]
            if c == '[' or c == '(' or c == '{':
                st.append(c)
            else:
                if len(st) == 0:
                    return False
                val = st.pop()
                if c == ']' and val != '[' or val == '(' and c != ')' or val == '{' and c != '}':
                    return False
        return len(st) == 0


if __name__ == "__main__":
    s = Solution()
    res = s.isValid("([)]")
    print(res)
