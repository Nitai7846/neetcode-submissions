class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        n = len(temperatures)
        stack = []
        result = [0]*(n)
        i = 0
        stack.append(i)


        for j in range(1, n):

            while stack and temperatures[j] > temperatures[stack[-1]]:
                index = stack.pop()
                result[index] = j - index

            stack.append(j)
        
        return result

                
            







            


            



        