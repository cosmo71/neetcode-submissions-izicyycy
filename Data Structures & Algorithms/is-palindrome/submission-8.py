class Solution:
    def isPalindrome(self, s: str) -> bool:

       # sort it then == , N log N 
       # two pointers O(N)


        # initialize pointers
        left = 0
        right = len(s) - 1

        # while loop with condition

        while(left <= right):
            print(f"left: {left}")
            print(f"right: {right}")
            print(s[0].isalnum())
            
            while(not s[left].isalnum() and left < right):
                left+=1
            
            while(not s[right].isalnum() and left < right):
                right-=1
            
            
            if s[left].lower() != s[right].lower():
                return False
            
            left+=1
            right-=1
            

        
        return True

       



