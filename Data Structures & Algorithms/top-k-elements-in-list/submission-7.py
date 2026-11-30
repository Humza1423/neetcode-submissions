class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        res = []
        freqArr = [[] for i in range(len(nums) + 1)]


        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        
        for num in freq:
            freqArr[freq[num]].append(num)
        
        for i in range(len(freqArr) - 1, -1, -1):
            arr = freqArr[i]
            while arr and k > 0:
                res.append(arr.pop())
                k -= 1
            if k == 0:
                break
        return res
                
        