class Solution(object):
    def evalRPN(self, tokens):
        st = []
        for ch in tokens:
            if ch not in {"+", "-", "*", "/"}:
                st.append(int(ch))
            else:
                b = st.pop()
                a = st.pop()
                if ch == "+":
                    st.append(a + b)
                elif ch == "-":
                    st.append(a - b)
                elif ch == "*":
                    st.append(a * b)
                else:
                    # Use / instead of // to truncate toward zero
                    st.append(int(float(a) / b))
        return st[-1]
        """
        :type tokens: List[str]
        :rtype: int
        """
        