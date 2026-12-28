class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        # Brute force:
            # multiple everything before and after 
            # Two for loops for every nums[i] one that multiples everything before it and one that multiples everything after it 
        
        # prefix , suffix 
            # Two for loops for every nums[i], one after the other
                # one that multiples everything before it
                # one that multiples everything after it 

        
        # prefix = []
        # suffix = [0] * len(nums)

        # # first number in prefix is 1 and last number in suffix is 1

        # for i in range(len(nums)):
        #     if i == 0:
        #         prefix.append(1)
        #     else:
        #         prefix.append(nums[i-1] * prefix[i-1])

        # #print(prefix)
        # for i in range(len(nums) -1 , -1 , -1):
        #     #print(i)
        #     if i == len(nums)-1:
        #         suffix[i] = 1
        #     else:
        #         suffix[i] = suffix[i + 1] * nums[i + 1]
        

        # result = [prefix[i] * suffix[i] for i in range(len(prefix))]

        # #print(result)

            
        # return result



        prefix = []
        suffix = [0] * len(nums)

        # first number in prefix is 1 and last number in suffix is 1

        for i in range(len(nums)):
            if i == 0:
                prefix.append(1)
            else:
                prefix.append(nums[i-1] * prefix[i-1])

        suffix = 1

        for i in range(len(nums) -1 , -1 , -1):
            prefix[i] *= suffix
            suffix *= nums[i]
        

        #result = [prefix[i] * suffix[i] for i in range(len(prefix))]

        #print(result)

            
        return prefix

