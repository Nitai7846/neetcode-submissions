class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        for token in tokens:

            if token.lstrip('-').isdigit():
                num = int(token)
                stack.append(num)
            
            else:
                val2 = stack.pop()
                val1 = stack.pop()

                if token == "+":
                    new_val = val1 + val2 
                elif token == "-":
                    new_val = val1 - val2 
                elif token == "*":
                    new_val = val1 * val2
                elif token == "/":
                    new_val = int(val1 / val2) 
                
                stack.append(new_val)
        
        return stack[-1]
            
            

        