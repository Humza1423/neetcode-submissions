#okay so its sorted right so we going to use converging pointers and then use conditions based on which pointer si greater to determine what pointer moves
#make sure to return +1 for each index
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left=0
        right= len(numbers)-1

        while left<right:
            total= numbers[left] + numbers[right]
            if total == target:
                return [left+1, right+1]
            elif total>target:
                right-=1
            else:
                left+=1
            
        