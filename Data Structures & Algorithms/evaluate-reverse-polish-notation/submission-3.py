class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        if len(tokens) == 1:
            return int(tokens[0])

        stack = []

        for i in range(0,len(tokens)):
            if tokens[i] == "+" or tokens[i] == "-" or tokens[i] == "*" or tokens[i] == "/":
                num2 = stack.pop()
                num1 = stack.pop()
                if tokens[i] == "+":
                    stack.append(num1+num2)
                if tokens[i] == "-":
                    stack.append(num1-num2)
                if tokens[i] == "*":
                    stack.append(num1*num2)
                if tokens[i] == "/":
                    stack.append(int(num1/num2))

            else:
                stack.append(int(tokens[i]))

        return stack[0]