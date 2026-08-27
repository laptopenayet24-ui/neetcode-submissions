class Solution:

    def encode(self, strs: List[str]) -> str:
        encode_string=""
        for i in strs:
            encode_string+="#*"+i[::-1]
        return encode_string
    def decode(self, s: str) -> List[str]:
        l=s.split("#*")
        rl=[]
        for i in range(1,len(l)):
            rl.append(l[i][::-1])
        return rl