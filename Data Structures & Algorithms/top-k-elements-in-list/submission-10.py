#now i want to do this using bucket sort
#first make the freq
#so im going to make buckets based on the length of the thing and the buckets are just going to be []
#then im gonna loop through the buckets and if its not an int
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        final_answer=[]
        for num in nums:
            freq[num]= freq.get(num, 0) + 1
        buckets=[[] for x in range(len(nums)+1)]
        for key, value in freq.items():
            buckets[value].append(key)

        #i want to traverse backwards so imma get a bukcet i will do for num in bucket
        for i in range(len(buckets) - 1, -1, -1):
            for num in buckets[i]:
                final_answer.append(num)
                k-=1
                if k==0:
                    return final_answer

            

