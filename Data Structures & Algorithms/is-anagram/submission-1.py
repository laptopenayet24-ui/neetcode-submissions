class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def hash_maps(strings):
            hash_map={}
            for i in strings:
                if i in hash_map:
                    hash_map[i]+=1
                else:
                    hash_map[i]=1
            return hash_map
        if len(s) != len(t):
            return False
        h_m1=hash_maps(s)
        h_m2=hash_maps(t)
        return h_m1 == h_m2