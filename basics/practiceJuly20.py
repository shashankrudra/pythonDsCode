class Solution:
    @staticmethod
    def bubbleSort(arr):
        n = len(arr)
        for i in range(n - 1):
            swapFlag = False
            for j in range(n - i - 1):
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
                    swapFlag = True

            if not swapFlag:
                break
        return arr

    @staticmethod
    def selectionSort(arr):
        n = len(arr)

        for i in range(n - 1):
            minIndex = i
            for j in range(i + 1, n):
                if arr[j] < arr[minIndex]:
                    minIndex = j

            if minIndex != i:
                arr[i], arr[minIndex] = arr[minIndex], arr[i]

        return arr

    @staticmethod
    def insertionSort(arr):
        n = len(arr)
        for i in range(1,n-1):
            key = arr[i]
            for j in range(i+1):
                if arr[j] < key:
                    arr[j] = arr[j+1]
            arr[j] = key
        return arr


if __name__ == "__main__":
    arr = [4,1,45,99,-1,-4,23,12,30,14]
    Solution.insertionSort(arr)
    print(f"sorted array: {arr}")

    arr3 = [4,1,45,23,12,30,14]
    arr4 =  [x*2 for x in arr3 if x%2 ==0]
    print(arr4)

    x = [[j for j in range(10)] for i in range(10)]
    print(x)