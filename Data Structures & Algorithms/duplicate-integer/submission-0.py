class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        chk_lst=[]
        for i in nums:
            if i in chk_lst:
                return True
            else:
                chk_lst.append(i)
        return False