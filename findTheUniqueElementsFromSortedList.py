class Solution:

    @staticmethod
    def solve(arr):

        i = 0
        j = 1 #index of element till which place the elements are unique

        lastIndex = len(arr)
        while(i < lastIndex):

            if(arr[i]==arr[j]):
                i = i + 1

            if(arr[i]!=arr[j]):
                Solution.swap(arr, i, lastIndex-1)
                lastIndex = lastIndex - 1
                j = j + 1


        return arr[0:j]
    @staticmethod
    def swap(arr, i, j):
        tmp = arr[i]
        arr[i] = arr[j]
        arr[j] = tmp


if __name__ == "__main__":
    arr = [1,1,2,2,3,3,3,4,4,5,5,5,5,6]
          # i j
    newArr = Solution.solve(arr)
    print(newArr)