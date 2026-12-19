class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching_dict = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        for char in s:
            if char in (')', '}', ']'):
                if not stack or stack[-1] != matching_dict[char]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(char)
        return not stack