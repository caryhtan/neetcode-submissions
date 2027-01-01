class Solution:
    def isValid(self, s: str) -> bool:
        dic = {")" : "(", "}" : "{", "]" : "["}
        stk = []
        for c in s:
            if c not in dic:
                stk.append(c)
            else:
                if stk and stk[-1] == dic[c]:
                    stk.pop()
                else:
                    return False
        return not stk