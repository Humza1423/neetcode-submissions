class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product=1
        final_ans=[]
  
        left_n=[]
        right_n=[]
        for num in nums:
            left_n.append(product)
            product*=num
        product=1

        for num in reversed(nums):
            right_n.append(product)
            product*=num
        right_n.reverse()
        product=1
#now we just multiply like each index cus each one alrdy finds the product of left and right
        for i in range(len(nums)):
            product=left_n[i]*right_n[i]
            final_ans.append(product)


        


        
            
        return final_ans
