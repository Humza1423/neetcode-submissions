class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        memory={}
        final_list=[]
        for num in nums:
            memory[num]= memory.get(num, 0) + 1
        sorted_pairs= sorted(memory.items(), key=lambda x: x[1], reverse=True)
        for i in range(k):
            value=sorted_pairs[i][0]
            final_list.append(value)
        return final_list
            
        
        