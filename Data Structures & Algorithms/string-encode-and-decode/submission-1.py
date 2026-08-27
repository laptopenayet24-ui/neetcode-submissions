class Solution:

    def encode(self, strs: List[str]) -> str:
        encode_string=""
        for i in strs:
            encode_string+="#90"+i[::-1]
        return encode_string
    def decode(self, s: str) -> List[str]:
        l=s.split("#90")
        rl=[]
        for i in range(1,len(l)):
            rl.append(l[i][::-1])
        return rl