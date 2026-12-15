class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        result=[]

        strdick={}

        for st in strs:
            key = "".join(sorted(st)) 
            if key in strdick:
                strdick[key].append(st)
            else:
                strdick[key]=[st]
        
        for val in strdick.keys():
            result.append(strdick[val])
        return result