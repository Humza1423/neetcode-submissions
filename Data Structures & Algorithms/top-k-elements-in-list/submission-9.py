# so we have to maintain a counter of each that guarantees a hash map
#we have to go through map each one by freq into the hashmap
#we will sort the dict using .items then we will take , finaltop k elements so its gonna start as i<k gonna take [i][0] then add on to until 


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        memory={}
        final_answer=[]
        for num in nums:
            if num in memory:
                memory[num]=memory.get(num, 0) + 1
            else:
                memory[num]=1 
        sorted_answer=sorted(memory.items(), key=lambda x: x[1], reverse=True)
        i=0

        while i < k:
            final_answer.append(sorted_answer[i][0])
            i+=1
        return final_answer

        