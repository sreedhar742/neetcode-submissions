class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        numss=[]
        for i in nums:
            if i in numss:
                return True
            else:
                numss.append(i)
        return False