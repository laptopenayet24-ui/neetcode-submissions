class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final_hashmap={}
        for i in strs:
            sorted_i = "".join(sorted(i))
            if sorted_i in final_hashmap:
                final_hashmap[sorted_i].append(i)
            else:
                final_hashmap[sorted_i]=[i]
        final_list=list(final_hashmap.values())
        return final_list