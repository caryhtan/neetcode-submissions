class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dic = {"(" : ")", "[" : "]", "{" : "}"}

        for c in s:
            if c in dic:
                stack.append(c)
            else:
                if stack and c == dic[stack[-1]]:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0