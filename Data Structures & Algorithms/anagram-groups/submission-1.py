class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #first make a helper function to get the frequencies of the word
        memory={}

        def get_frequency(word):
            frequency={}
            for i in word:
                frequency[i]= frequency.get(i, 0) + 1 
            return frequency
        
        
        for word in strs:
            frequency = get_frequency(word)
            identifier = tuple(sorted(frequency.items()))
            if identifier in memory:
                memory[identifier].append(word)
            else:
                memory[identifier]= [word]
        return list(memory.values())




        
        