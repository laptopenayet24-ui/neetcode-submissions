class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
            hash={}
            for i in strs:
                sort_str="".join(sorted(i))
                if sort_str in hash:
                    hash[sort_str]+=[i,]
                else:
                    hash[sort_str]=[i]
            return list(hash.values())