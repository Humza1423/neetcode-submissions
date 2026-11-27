class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        memory_s={}
        memory_t={}
        #putting the string characters into the hash map
        for char in s:
            if char in memory_s:
                memory_s[char]+=1
            else:
                memory_s[char]=1
        for char in t:
            if char in memory_t:
                memory_t[char]+=1
            else:
                memory_t[char]=1
        if memory_s == memory_t:
            return True
        return False



        