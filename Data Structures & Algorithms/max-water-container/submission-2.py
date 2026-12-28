class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Brute force: two for loops
        # Two pointers
            # left and right at both ends of the array
            


        left, right = 0, len(heights) - 1

        max_area = 0
        area = 0

        while (left < right):

            area = min(heights[left], heights[right]) * (right - left)
            max_area = max(max_area, area)
            

            if heights[left] > heights[right]:
                right -=1
            else:
                left +=1
        

        return max_area