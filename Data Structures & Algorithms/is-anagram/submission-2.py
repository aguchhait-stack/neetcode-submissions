class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = {}
        for i in s.lower():
            count[i] = count.get(i,0)+1
        for i in t.lower():
            count[i] = count.get(i,0)-1

        return all(i==0 for i in count.values())

        