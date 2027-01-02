class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        a=s.split()
        b=''
        for i in range(k):
            b=b+a[i]+' '
        b=b.strip()
        return b