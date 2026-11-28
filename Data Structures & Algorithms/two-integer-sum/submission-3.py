class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        memory = {}
        for j in range(len (nums)):
            memory[nums[j]]=j

        for i in range(len(nums)):
            needed = target - nums[i]
        
            if needed in memory and memory[needed]!=i:
                return [i, memory[needed]]



            