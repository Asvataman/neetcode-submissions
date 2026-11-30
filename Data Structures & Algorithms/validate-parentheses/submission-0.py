class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in range(len(s)):
            if s[i] in ['(', '{','[']:
                stack.append(s[i])
            else:
                try:
                    chk = stack.pop()
                    if chk+s[i] in ['[]','{}','()']:
                        continue
                    else:
                        return False
                except:
                    return False
        return len(stack) == 0
