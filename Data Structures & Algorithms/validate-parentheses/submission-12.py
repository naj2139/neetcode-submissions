class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs={'(':')', '[':']', '{':'}'}
        value = list(pairs.values())
        key = list(pairs.keys())

        if len(s) % 2 != 0:
            return False

        hasKey = 0
        hasValue = 0
        for char in s:
            if char in key:
                hasKey = 1
            if char in value:
                hasValue = 1
        
        if hasKey != 1 or hasValue != 1:
            return False
        
        for idx in range(len(s)):
            if s[idx] in value:
                if len(stack) != 0 and s[idx] == pairs[stack[-1]]:
                    stack.pop(-1)
                else:
                    return False
            else:
                stack.append(s[idx])      
        
        if len(stack) != 0:
            return False
            
        return True



