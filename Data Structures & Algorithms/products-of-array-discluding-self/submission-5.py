#okay so at each point, I need to basically find the 
#product of all the numbers to the left, have an accumulator product that start at 1 and then loop through and keep appending

#product of all the numbers to the right, iterate backwards, do the same thing then reverse it
#multiply both arrays together

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #finding the left side
        product=1
        left_side=[]
      

        for num in nums:
            left_side.append(product)
            product*=num
        #now imma do the right side
        product=1
        right_side=[]

        for i in range(len(nums)-1, -1, -1):
            
            left_side[i]*=product
            product*=nums[i]
        
        return left_side

      




        


        