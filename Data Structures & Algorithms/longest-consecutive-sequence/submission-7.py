class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
       
        # check if it has a left 
            # if left exists this isnt a start
        
        # if there is no left 
            # could be a start
            # cehck if it has stuff on the right
        

        if len(nums) == 0:
            return 0

        s = set(nums)

        starts = []

        for n in s:
            if n - 1 not in s and n + 1 in s:
                starts.append(n)
            
        if len(starts) == 0:
            return 1
        
        max_count = 0

        for start in set(starts):
            count = 0

            tmp = start

            print(tmp)

            while tmp + 1 in s:
                tmp+=1
                count+=1

            print(count)

            if max_count < count:
                max_count = count
            
        return max_count + 1
