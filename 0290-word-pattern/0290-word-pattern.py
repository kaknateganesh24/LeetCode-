class Solution(object):
    def wordPattern(self, pattern, s):
        count_st={}
        count_ts={}
        words = s.split()
        if len(pattern) != len(words):
            return False
        for i in range(len(pattern)):
            c1=pattern[i]
            c2=words[i]
            if c1 in count_st and count_st[c1] != c2:
                return False
            elif c2 in count_ts and count_ts[c2] != c1:
                return False
            count_st[c1]=c2
            count_ts[c2]=c1
        return True