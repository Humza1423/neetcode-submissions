class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        memory={}
        def frequency_map (word):
            buckets= [0]*26
            for i in range(len(word)):
                bucket_n=ord(word[i])-97
                buckets[bucket_n]+=1
            return tuple(buckets)
            
        for word in strs:
            identifier=frequency_map(word)
            if identifier in memory:
                memory[identifier].append(word)
            else:
                memory[identifier]=[word]
        return list(memory.values())

