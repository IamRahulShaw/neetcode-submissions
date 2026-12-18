class Solution:
    def isValid(self, s: str) -> bool:
        bucket = [0] * len(s)
        j = -1
        i = len(s) - 1
        if len(s) == 1:
            return False
        if s[i] in ("(", "{", "["):
            return False
        while i >= 0:
            if s[i] in (")", "}", "]"):
                j += 1
                bucket[j] = s[i]
                i -= 1
            else:
                if (
                    (s[i] == "{" and bucket[j] == "}")
                    or (s[i] == "(" and bucket[j] == ")")
                    or s[i] == "["
                    and bucket[j] == "]"
                ):
                    j -= 1
                    i -= 1
                else:
                    return False
        if not j == -1:
            return False
        return True
