class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # Brute force: two pointers O(N^2)
            #   i = 0, j = 1 --> j < len(nums)
            #   i = 1, j = i + 1 --> j < len(nums)
            #   i < range(len(nums) - 1)
            #   i < range(i, len(nums) - 1)
        
        # hash map O(N)
            # target - nums[0] = diff
            # if diff is in the nums then we found the solution 
            # if not we iterate through the entire array

        

        m = {}

        for i in range(len(nums)):

            diff = target - nums[i]

            if diff in m:
                return [m[diff], i]

            else:
                m[nums[i]] = i
        
        print(m)
        return []


