class Solution:

    def encode(self, strs: List[str]) -> str:
        s= ""
        for word in strs:
            s+= str(len(word))+"$"+word
        return s

    def decode(self, s: str) -> List[str]:
        final_result=[]
        length=""
        i=0

        while i < len(s):
            while s[i]!="$":
                length+=s[i]
                i+=1
            final_result.append(s[i+1: i+1+int(length)])
            i+=1+int(length)
            length=""
        return final_result
