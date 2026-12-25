#okay make a hash set of nums so i can do lookups
#check loop through and check if each number is a starting
#its a starting if the num - 1 does not exist so imma use not   
    #count=1, check the next number in it, then the next, this can be a While
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        memory=set(nums)
        longest=0
        for num in memory:
            count=1
            current=num
            

            if num - 1 not in memory:
                while current+1 in memory:
                    count+=1
                    current+=1
                longest=max(longest, count)

        return longest
            
        





        




            




        