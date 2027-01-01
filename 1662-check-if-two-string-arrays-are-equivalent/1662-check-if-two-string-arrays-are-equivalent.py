class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        w1=''
        w2=''
        for i in word1:
            w1+=i
        for j in word2:
            w2+=j
        if len(w1)!=len(w2):
              return False
        for k in range(len(w1)):
            if w1[k]!=w2[k]:
                return False
        return True
