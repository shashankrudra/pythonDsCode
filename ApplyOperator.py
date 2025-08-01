class Solution:

    operators = ["+","-","*","/"]
    def performOp(op):
        opArr = []
        for tOp in op:

            tVal = tOp
            match tOp:
                case "+":
                    num1, num2 = (opArr.pop(), opArr.pop())
                    tVal = num2 + num1
                case "-":
                    num1, num2 = (opArr.pop(), opArr.pop())
                    tVal = num2 - num1
                case "*":
                    num1, num2 = (opArr.pop(), opArr.pop())
                    tVal = num2 * num1
                case "/":
                    num1, num2 = (opArr.pop(), opArr.pop())
                    tVal = num2 / num1
                case _:
                    tVal = int(tOp)

            opArr.append(tVal)

        return opArr.pop()

    #operation string
    opTokens = ["5", "4", "-", "5", "*", "9"]
    print(performOp(op=opTokens))
