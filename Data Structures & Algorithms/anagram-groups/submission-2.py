class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        groups = {}
        for word in strs:
            seen = [0]*26
            for char in word:
                seen[ord(char)-ord('a')] += 1
            if tuple(seen) in groups:
                groups[tuple(seen)].append(word)
            else:
                groups[tuple(seen)] = [word]
        for word_list in groups.values():
            result.append(word_list)
        return result
                    
        
        
                    