class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #edge case
        if len(s) == 0:
            return 0

        l = 0
        r = 0

        res = 1
        chars_in_sub = set()
        while r < len(s):
            #case 1 - s[r] not in set
            if s[r] not in chars_in_sub:
                chars_in_sub.add(s[r])
                res = max(len(chars_in_sub),res)
                r += 1
            
            else:
                while s[r] in chars_in_sub:
                    chars_in_sub.remove(s[l])
                    l += 1
        
        return res
            
