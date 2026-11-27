
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        memory_s={}
        memory_t={}
        #putting the string characters into the hash map
        for char in s:
            memory_s[char]=memory_s.get(char, 0) + 1
        for char in t:
            memory_t[char]=memory_t.get(char, 0) + 1
        return memory_s == memory_t
           


        