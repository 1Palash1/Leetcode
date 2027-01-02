class Solution(object):
    def secondHighest(self, s):
        fir=-1
        sec=-1
        for c in s:
            if c.isdigit():
                dig=int(c)
                if dig>fir:
                    sec=fir
                    fir=dig
                elif dig<fir and dig>sec:
                    sec=dig
        return sec