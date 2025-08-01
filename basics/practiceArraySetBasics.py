import numpy as np
from collections import deque
from queue import Queue
class practiceArraySetBasics:
    def practiceArray1(self):
        arr = ["a","b"]
        for i in arr:
            print(i)

        arrLen = len(arr)
        for i in range(0,arrLen):
            print(arr[i])

        tSet = set()
        tSet.add("b")
        tSet.add("b")
        tSet.add("busy")
        tSet.add('easy')

        for setEl in tSet:
            print(setEl)


        #tSet.remove('easy1')
        tSet.remove('easy')

        for setEl in tSet:
            print(setEl)

        tSet.discard('b32')

        for setEl in tSet:
            print(setEl)

        tSet.add("c")
        tSet.add('e')

        for setEl in tSet:
            print(setEl)

        print("--------------- after this -----------")
        tl = tSet.pop()
        print(f"popped element: {tl}")

        for setEl in tSet:
            print(setEl)

        print("Hello", end="")  # Output: Hello (no newline)
        print("World")

    def practiceArray2(self):
        tSet = {'1', '2','3','4'}
        for iNum, num in enumerate(tSet):
            print(f"iNum: {iNum} num: {num}")

        dp = [0]*5*3
        print(dp)



        print(f"first element of set: {list(tSet)[0]}")
        print(f"last element of set: {list(tSet)[len(tSet)-1]}")


        #tSetRev =list(tSet)[0,len(tSet),-1]

        tArr = ['1', '2','3','4']
        print(f"the array: {tArr}")
        print(f"first element of array: {tArr[0]}")
        print(f"last element of array: {tArr[len(tArr) - 1]}")

        stArr = tArr[0:len(tArr)]
        print(f"sub array: {stArr}")

        # Example tArr (replace with your actual array)
        tNumArr = np.array([[0, 1, 2, 3],
                         [4, 5, 6, 7],
                         [8, 9, 10, 11]])

        stArr = tNumArr[1:, 2:]
        print(f"numpy sub array: {stArr}")


        #reverse array
        tArr2 = ['1', '2', '3', '4']
        rArr = tArr2[::-1]
        print(f"reverse array: {rArr}")


    def reverseArray1(self, arr):
        stIndex = 0; endIndex = len(arr)-1
        while(stIndex < endIndex):
            stEl = arr[stIndex]
            endEl = arr[endIndex]
            arr[stIndex] = endEl
            arr[endIndex] = stEl
            stIndex += 1
            endIndex -= 1
        return arr
    def practiceArray3(self):
        # reverse array write some code
        tArr2 = ['1', '2', '3', '4']
        rArr = self.reverseArray1(tArr2)
        print(f"reverse array: {rArr}")


    def dequeTest(self):
        print("--------------- after this -----------")
        pQ = deque()
        pQ.append(1)
        pQ.append(10)
        pQ.append(12)
        pQ.append(3)
        pQ.append(100)
        print(pQ.pop())
        print(pQ.popleft())
        pQ.appendleft(101)
        print(pQ)

    def queueTest(self):
        print("--------------- after this -----------")
        pQ = Queue()
        pQ.put(1)
        pQ.put(10)
        pQ.put(12)
        pQ.put(3)
        pQ.put(100)
        print(pQ)
        print(pQ.get())
        print(pQ)

    def workWithDict(self):
        print("--------------- after this -----------")
        tDict = {'ram':20, 'shyam':18}
        for key in tDict.keys():
            print(f"key:{key}, value:{tDict[key]}")

        for key in tDict:
            print(f"key:{key}, value:{tDict[key]}")

    '''      
    fib(1) = 1
    fib(2) =1
    fib(3) = 1 + 1 = 2
    fib(4) = 2 + 1 = 3
    fib(5) = 3 + 2 = 5
    fib(6) = 5 + 3 
    fib(7) = 8 + 5 
    '''
    def fibWithMemoization(self, n):
        dp = [0] * (n+1)

        i = 0
        while(i<=n):
            if i <= 1:
                dp[i]=i
            else:
                b = dp[i-1] + dp[i-2]
                dp[i]  = b
            i += 1
        print(dp[n])


    def findUniq(self):
        tArr2 = [1,2,3,4,2,3,4,1]
        tUniq = 0
        for el in tArr2:
            tUniq = tUniq ^ el

        if tUniq == 0:
            print("there is no unique number")
        else:
            print(f"uniq number: {tUniq}")

    @staticmethod
    def merge2(left, right):
        merged_list = []
        i = 0  # Pointer for the left list
        j = 0  # Pointer for the right list

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                merged_list.append(left[i])
                i += 1
            else:
                merged_list.append(right[j])
                j += 1

        while i < len(left):
            merged_list.append(left[i])
            i += 1

        while j < len(right):
            merged_list.append(right[j])
            j += 1


        return merged_list

if __name__ == "__main__":
    #n = 7
    #print(practiceArraySetBasics().fibWithMemoization(n))
    #practiceArraySetBasics().findUniq()
    left = [1,3,6,8]
    right = [9,11,14,18]
    mergedArr = practiceArraySetBasics().merge2(left, right)
    print(f"merged array: {mergedArr}")