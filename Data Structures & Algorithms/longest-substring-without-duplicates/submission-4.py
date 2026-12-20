class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        seen = set()
        longest = 0
        while right < len(s):
            if s[right] in seen:
                while left < right and s[right] in seen:
                    seen.discard(s[left])
                    left += 1
            seen.add(s[right])
            longest = max(longest, len(seen))
            right += 1
            
        return longest
