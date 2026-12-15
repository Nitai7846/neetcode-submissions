class Solution:
    def calPoints(self, operations: List[str]) -> int:

        stack = []

        for case in operations:

            if case == "+":
                ele2 = stack[-1]
                ele1 = stack[-2]
                val = ele1 + ele2
                stack.append(val)

            elif case == "C":
                stack.pop()

            elif case == "D":
                val = stack[-1] * 2
                stack.append(val)

            else:
                stack.append(int(case))

        return sum(stack)
        