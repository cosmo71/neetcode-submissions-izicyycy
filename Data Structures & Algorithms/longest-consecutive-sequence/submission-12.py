class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
       
      # sort nums N log N
        # iterate through nums and get the count of each subsequence and in the same loop you can also check if its the max count


      # 
      # use a set
      # for each value check if there is a number before it ->  O(N)
        # if yes there is no starting number
        # if no subsequenece can start from here, also it should have a number to the right 

        # collect all of the starting numbres -> max vals can be k 
        # for each starting number find how many conseqeutive numbers there are after it and get max count 


        # set for quick lookups

        if len(nums) == 0:
            return 0

        s = set(nums)

        starting_numbers = []

        for n in nums:
            if n - 1 not in s and n + 1 in s:
                starting_numbers.append(n)

        starting_numbers = list(set(starting_numbers))

        if len(starting_numbers) == 0:
            return 1
        
        max_count = 0

        #print(starting_numbers)
        for n in starting_numbers:
            start = n
            count = 0
            while(start in s):
                start+=1
                count+=1
            
            #print(count)
            
            max_count = max([count, max_count])
        
        return max_count



         