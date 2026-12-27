class Solution:
    def decodeString(self, s: str) -> str:
        # when you hit a bracket, you:
            # 1) look at value before bracket, n
            # 2) considering helper function for copewithbracket
        
        # bracket hit
        stack = []
        string = ""
        number = 0

        for c in s:
            if c == "[":
                # saving progress
                stack.append(number)
                stack.append(string)
                # starting fresh
                string = ""
                number = 0
            elif c == "]":
                before = stack.pop()
                count = stack.pop()
                string = "".join([string]*count)
                string = "".join([before,string])
            elif c.isdigit():
                number = int("".join([str(number),str(c)]))
            
            else:
                string = "".join([string, c])

        return string