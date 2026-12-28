class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
       # brute force O (N^3
       # Two pointers with hash map but needs sorted list: O(N^2)

        nums.sort()

        
        result = []
        

        for i, n in enumerate(nums):
            left, right = i+1, len(nums) - 1
            m = {}

            if i > len(nums)-2:
                continue
            
            while(left < right):
                
                if nums[left] + n + nums[right] == 0 and [nums[left], n, nums[right]] not in result:
                    result.append(
                        [nums[left], n, nums[right]]
                )
                    left +=1
                    right-=1
                elif nums[left] + n + nums[right] > 0:
                    right -=1
                else:
                    left+=1
                

        
        return result
                