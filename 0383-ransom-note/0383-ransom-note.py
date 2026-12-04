class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        seen={}
        for var in magazine:
            if var in seen:
                seen[var]+=1
            else:
                 seen[var]=1
        for char in ransomNote:
            if char in seen and seen[char]>0:
                seen[char]-=1
            else:
                return False
        return True
        