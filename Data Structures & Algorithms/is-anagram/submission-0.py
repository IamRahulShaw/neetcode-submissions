class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s = {}
        count_t = {}
        for char in s:
            if char in count_s:
                count_s[char] += 1
            else:
                count_s[char] = 1
        
        for char in t:
            if char in count_t:
                count_t[char] += 1
            else:
                count_t[char] = 1
        
        if len(count_s) != len(count_t):
            return False
        
        for char in count_s:
            if char not in count_t:
                return False
            if count_s[char] != count_t[char]:
                return False
        
        return True