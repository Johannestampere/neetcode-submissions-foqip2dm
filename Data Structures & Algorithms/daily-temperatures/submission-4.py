class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:              
        
        dayStack = []
        res = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while dayStack and temperatures[i] > temperatures[dayStack[-1]]:
                oldIdx = dayStack.pop()
                res[oldIdx] = i - oldIdx

            dayStack.append(i)
        
        return res