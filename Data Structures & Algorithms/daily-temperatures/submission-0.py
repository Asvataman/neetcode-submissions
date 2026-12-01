class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # (temp, idx)
        stack = []
        res = [0] * len(temperatures)
        for i in range(len(temperatures)):
            if len(stack) == 0:
                stack.append((temperatures[i], i))
                continue
            while len(stack) > 0 and temperatures[i] > stack[-1][0]:
                val = stack.pop()
                res[val[1]] = i - val[1]
            stack.append((temperatures[i], i))
        return res




        