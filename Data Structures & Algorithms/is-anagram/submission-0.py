class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sdic={}
        rdic={}
        if len(s)==len(t):
            pass
        else:
            return False 
        
        for i in s:
            if i in sdic:
                sdic[i]+=1
            else:
                sdic[i]=1
        
        for i in t:
            if i in rdic:
                rdic[i]+=1
            else:
                rdic[i]=1
        print(rdic)
        print(sdic)
        if rdic==sdic:
            return True
        else:
            return False