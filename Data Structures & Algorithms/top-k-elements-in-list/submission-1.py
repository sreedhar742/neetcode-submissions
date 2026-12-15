class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        numdic={}

        for num in nums:
            numdic[num]=numdic.get(num,0)+1
        return sorted(numdic, key=numdic.get, reverse=True)[:k]