class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        chk_lst={}
        for i in range(len(nums)):
            if nums[i] in chk_lst:
                return True
            else:
                chk_lst[nums[i]]=i
        return False