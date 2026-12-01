class Solution(object):
    def isAnagram(self, s, t):
        l1=[]
        l2=[]
        for char in sorted(s):
            l1.append(char)
        for var in sorted(t):
            l2.append(var)
        if l1 == l2:
            return True
        else:
            return False

        