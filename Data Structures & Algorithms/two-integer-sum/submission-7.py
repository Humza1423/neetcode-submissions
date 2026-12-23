#okay so basically imma need to make another value target_real check for this in the hash map
#target_real gonna be target-current index check if thats in the hash map then return its value: 
#hash map so dictionary the value is gonna be the index

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        memory={}
        final_answer=[]
        for i, num in enumerate(nums):
            target_real=target-num

            if target_real in memory:
                final_answer.append(memory.get(target_real))
                final_answer.append(i)
            else:
                memory[num]=i
        return final_answer

            

            
