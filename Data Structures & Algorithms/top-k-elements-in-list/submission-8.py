class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       
        frequencies={}
        final_list=[]
        for num in nums:
            frequencies[num]= frequencies.get(num, 0) + 1

        buckets = [[] for i in range(len(nums)+1)]
        
        for num, freq in frequencies.items():
            buckets[freq].append(num)
        
        while k>0:
            bucket=buckets.pop()
            for num in bucket:
                final_list.append(num)
                k-=1
        return final_list


        


        