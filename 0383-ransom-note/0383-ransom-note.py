class Solution(object):
    def canConstruct(self, ransomNote, magazine):
       count_s={}
       count_t={}
       for char in ransomNote:
        if char in count_s:
            count_s[char]+=1
        else:
            count_s[char]=1
       for var in magazine:
        if var in count_t:
            count_t[var]+=1
        else:
            count_t[var]=1
       for char in count_s:
        if char  not in count_t or count_t[char]<count_s[char]:
            return False
       return True