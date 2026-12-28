class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        dup = {}

        for n in nums:
            if n not in dup:
                dup[n] = 1
            else:
                return True    

        
        return False
        