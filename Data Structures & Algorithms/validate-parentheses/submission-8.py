class Solution:
    def isValid(self, s: str) -> bool:

        closeToOpen = {")":"(", "]":"[", "}":"{"}
        stack = []
        n = len(s)

        for i in range(0, n):

            if s[i] in closeToOpen and stack:
                if stack[-1] == closeToOpen[s[i]]:
                    stack.pop()
                else:
                    return False
            
            else:
                stack.append(s[i])
        
        if stack:
            return False
        else:
            return True

        