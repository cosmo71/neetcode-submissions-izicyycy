class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # store chars of s in a dict and counts
        # if chars in t in dict , substract the counts -- what if all counts are no 0 then False


        if len(s) != len(t):
            return False

        mapS = {}
        mapT = {}


        for i in range(len(s)):
            mapS[s[i]] = mapS.get(s[i], 0) + 1
            mapT[t[i]] = mapT.get(t[i], 0) + 1
        
        return mapS == mapT

