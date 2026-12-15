class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        numsdic={}
        for i in range(len(nums)):
            if target-nums[i] not in numsdic:
                numsdic[nums[i]]=i
            else:
                return [numsdic[target-nums[i]],i]
        