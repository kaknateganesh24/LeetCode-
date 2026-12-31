class Solution(object):
    def groupAnagrams(self, strs):
        result={}# ek diaty banayi bhia 
        for char in strs:# sare stribg ko travers kara 
            key = "".join(sorted(char))
            if key not in result:
                result[key]=[]
            result[key].append(char)
        return list(result.values())