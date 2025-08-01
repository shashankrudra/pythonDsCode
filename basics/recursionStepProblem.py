class RecursionStepProblem:

    @staticmethod
    def findNumberOfWays(n):
        #can be climbed in 1 step or 2 steps at a time
        if n == 0:
            raise ValueError("not a valid input. should be > 0")
        elif n <= 2:
            return n

        numWays = RecursionStepProblem.findNumberOfWays(n-1) + RecursionStepProblem.findNumberOfWays(n-2)
        return numWays

    @staticmethod
    def printArrayRecursive(arr, len, index):
        if index >= len:
            return
        else:
            print(arr[index], end=",")
            index += 1
            RecursionStepProblem.printArrayRecursive(arr, len, index)

    @staticmethod
    def checkIfArrayIsSorted(arr):
        if len(arr) <= 1:
            return True
        else:
            if arr[0] > arr[1]:
                return False

            RecursionStepProblem.checkIfArrayIsSorted(arr[1:])

    @staticmethod
    def getSubsequence(str, subs):
        if len(str) == 0:
            return str

        tSub = RecursionStepProblem.getSubsequence(str[1:], subs)
        theSub = (str[0] +  tSub._1, tSub._2)
        subs.append(str[0] +  tSub._1)
        subs.append(tSub._2)

        return theSub





if __name__ == "__main__":
    #numSteps = 0
    #print(f"{numSteps} steps can be climbed in {RecursionStepProblem.findNumberOfWays(numSteps)}")

    arr = [1,3,4,5,6,6,8]
    RecursionStepProblem.printArrayRecursive(arr, len(arr), 0)