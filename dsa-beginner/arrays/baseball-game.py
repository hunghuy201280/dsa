class Solution:
    def calPoints(self, ops: list[str]) -> int:
        stack=[]
        for i in range(len(ops)):
            lStack=len(stack)
            match ops[i]:
                case "+":
                    stack.append(stack[lStack-1]+stack[lStack-2])
                case "D":
                    stack.append(stack[lStack-1]*2)
                case "C":
                    stack.pop()
                case _:
                    stack.append(int(ops[i]))
        return sum(stack)



if __name__ == "__main__":
    s = Solution()
    res = s.calPoints(["5","2","C","D","+"])
    print(res)
