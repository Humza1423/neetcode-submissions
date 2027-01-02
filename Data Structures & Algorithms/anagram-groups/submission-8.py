class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        memory={}

        for i in range(len(strs)):
            sorted_string="".join(sorted(strs[i]))
            if sorted_string in memory:
                memory[sorted_string].append(strs[i])
            else:
                memory[sorted_string]=[strs[i]]
        return list(memory.values())
        