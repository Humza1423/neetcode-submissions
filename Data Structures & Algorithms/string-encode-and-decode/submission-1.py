class Solution:

    def encode(self, strs: List[str]) -> str:
      
        new_string=[]
        for word in strs:
            new_string.append(str(len(word))+"#"+word)

        return "".join(new_string)
        
    def decode(self, s: str) -> List[str]:
        #looping through the function for the whole length but we gonna use while bec we have to control our jumps cus as soon as we hit the hashtage after that we have to jump the length
        i=0
        length=""
        result=[]
        while i < len(s):
            while s[i] != "#":
                length+=s[i]
                i+=1
            result.append(s[i+1 : i+1+int(length)])
            i=i+1+int(length)
            length=""
        return result

            


        