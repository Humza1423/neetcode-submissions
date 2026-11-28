class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        memory = {}

        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in memory:
                return [memory[needed], i]
            memory[nums[i]]=i


        
            



            