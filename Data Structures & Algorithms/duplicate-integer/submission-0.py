class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        org_list = []
        for i in nums:
            if i in org_list:
                return True
            org_list.append(i)
        return False