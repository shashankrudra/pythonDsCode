'''
Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]

Input: nums = [0,1,1]
Output: []

Input: nums = [0,0,0]
Output: [[0,0,0]]
'''

class Solution:

    @staticmethod
    def solve(nums):
        numsLen = len(nums)

        if (numsLen <= 2):
            return []

        triplets = set()

        for i in range(0, numsLen-2):
            for j in range(i+1, numsLen):
                    tSum = nums[i] + nums[j]
                    tIndx = [k for k in range(j + 1, numsLen) if nums[k] == -1 * tSum]
                    #tIndx = [k for k, value in enumerate(nums[j + 1: numsLen]) if nums[k] == -1 * tSum]
                    #tIndx = [index for index, value in enumerate(nums) if value == -1*tSum]

                    for k in tIndx:
                        if(k != i and k != j):
                            triplets.add(tuple(sorted([nums[i], nums[j], nums[k]])))


        return [list(t) for t in triplets]

    @staticmethod
    def solveSorted(nums):
        numsLen = len(nums)

        if (numsLen <= 2):
            return []

        triplets = set()
        nums.sort()

        for i in range(0, numsLen-2):
            left = i+1
            right = numsLen-1

            while (right > left):
                tSum = nums[i] + nums[left] + nums[right]
                if(tSum > 0):
                        right -= 1
                elif(tSum < 0):
                        left += 1
                else:
                    triplets.add(tuple(sorted([nums[i], nums[left], nums[right]])))
                    left += 1
                    right -= 1

        return [list(t) for t in triplets]


if __name__ == "__main__":
    arr = [-1, 0, 1, 2, -1, -4]


    #triplets = Solution.solve(arr)
    triplets = Solution.solveSorted(arr)
    print(triplets)



