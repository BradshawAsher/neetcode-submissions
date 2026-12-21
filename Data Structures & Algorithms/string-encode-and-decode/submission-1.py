class Solution:

    def encode(self, strs: List[str]) -> str:
        #length, then #, then word
        res = []
        for s in strs:
            res.append(f"{len(s)}#{s}")
        
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []

        i = 0

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1
            
            length = int(s[i:j]) #find the delimeter
            
            i = j + 1
            res.append(s[i: i + length])
            i += length #move on to the next thing

        return res
