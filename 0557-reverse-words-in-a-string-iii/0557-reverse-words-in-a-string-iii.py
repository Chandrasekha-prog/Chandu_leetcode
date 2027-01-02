class Solution:
    def reverseWords(self, s: str) -> str:
        r=''
        a=s.split()
        for i in a:
            r+=i[::-1]+' '
        r=r.strip()
        return r
