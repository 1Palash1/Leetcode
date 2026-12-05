class Solution(object):
    def resultingString(self, s):
        st=[]
        for i in s:
            if st:
                diff=abs(ord(st[-1])-ord(i))
                if diff==1 or diff==25:
                    st.pop()
                    continue
            st.append(i)
        return "".join(st)