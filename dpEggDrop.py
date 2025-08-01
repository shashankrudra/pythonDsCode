'''

2 eggs n floor

input : n = 2
output : minMoves = 2

input : n = 100
output : minMoves = 14


'''

import sys
class Solution:

    @staticmethod
    def solve(numFloor, numEggs):
        minNumberOfWays = sys.maxsize

        if(numFloor <=1):
            return numFloor

        if(numEggs == 0):
            return numEggs

        for i in range(1, numFloor):
            numWays = 1 + max(Solution.solve(numEggs-1, numFloor-i),
                              Solution.solve(numEggs, numFloor-1))
            numWays = min(minNumberOfWays, numWays)
        return 0


if __name__ == "__main__":
    floors = 2

    newArr = Solution.solve(arr)
    print(newArr)