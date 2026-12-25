
class Solution(object):
    def isIsomorphic(self, s, t):
        if len(s) != len(t):
            return False

        d = {}

        for i in range(len(s)):
            if s[i] in d:
                if d[s[i]] != t[i]:
                    return False
            else:
                if t[i] in d.values():
                    return False
                d[s[i]] = t[i]

        return True
