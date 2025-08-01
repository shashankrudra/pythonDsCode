
'''
Input: nums = [3,2,3]
Output: 3

Input: nums = [2,2,1,1,1,2,2]
Output: 2

'''

class Solution:

    @staticmethod
    def solve(arr):
        majEl = arr[0]
        count = 1
        lenArr = len(arr)

        for i in range(1, lenArr):
            if(arr[i] ==  majEl):
                count += 1
            else:
                count -= 1
                if(count == 0):
                    majEl = arr[i]
                    count = 1

        countEl = 0
        for num in arr:
            if num == majEl:
                countEl += 1

        if(countEl > lenArr / 2):
            return majEl
        else:
            return -1

if __name__ == "__main__":
    arr = [2, 2, 1, 1, 1, 2, 2, 1, 1]
    #arr = [2, 2, 1, 1, 1, 2, 2, 0, 0, -3, 1, 8, 7, -4, -4]
    #arr = [3, 2, 3, 2, 2]
    majEl = Solution.solve(arr)
    print(majEl)