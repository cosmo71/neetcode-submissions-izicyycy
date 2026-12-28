class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # store chars of s in a dict and counts
        # if chars in t in dict , substract the counts -- what if all counts are no 0 then False



        m = {}

        # get the counts for each char in s
        for i in s:
            m[i] = m.get(i, 0) + 1
        

        # subtract the counts for each char in t

        for i in t:
            if i not in m:
                return False
            else:
                m[i] = m[i] - 1

                if m[i] < 0:
                    return False    
        
        for i in m:
            if m[i] > 0 :
                return False
        

        return True
