class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        l = 0
        m = {}
        maxLongestSubstring = 0

        for r in range(len(s)):
            window_len = r - l + 1
            m[s[r]] = m.get(s[r], 0) + 1

            while(window_len - max(m.values()) > k):
                m[s[l]] = m[s[l]]  - 1
                l+=1
                window_len = r - l + 1
            
            maxLongestSubstring = max(r-l+1, maxLongestSubstring)
            
        
        return maxLongestSubstring