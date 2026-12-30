#so i know that something is the start of the seq if num-1 DNE in the set
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        current_length=0
        max_length=0
        memory=set(nums)

        for num in memory:

            if num-1 not in memory:
                current_length=1
                current_num=num

                while current_num+1 in memory:
                    current_num+=1
                    current_length+=1
                
                max_length=max(max_length, current_length)
        
        return max_length
                    




        