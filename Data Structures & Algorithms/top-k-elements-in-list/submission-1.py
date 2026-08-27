class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict={}
        rlist=[]
        for i in nums:
            if i not in dict:
                dict[i]=1
            else:
                dict[i]+=1
        for i in range(k):
            keys=list(dict.keys())
            values=list(dict.values())
            indx=values.index(max(values))
            high_freq=keys[indx]
            rlist.append(high_freq)
            del dict[high_freq]
            
        return rlist