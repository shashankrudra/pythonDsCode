class Solution:

    @staticmethod
    def solve2(n):
        if(n==1):
            return 1
        if(n==2):
            return 2
        dp = [0] * (n+1)
        dp[1] = 1
        dp[2] = 2

        for i in range(3,n+1):
            dp[i] =  dp[i-2] + dp[i-1]

        return dp[n]

    @staticmethod
    def solve(n):
        if (n == 1):
            return 1
        if (n == 2):
            return 2
        step1 = 1
        step2 = 2


        for i in range(3, n + 1):
            tmp = step1 + step2
            step1 = step2
            step2 = tmp

        return step2

'''
first stair (
    to 1 
)
2nd - (
    to 1, 1 to 2,
    to 2,
)
3rd (
    to 1, 1 to 3

    to 1, 1 to 2, 2 to 3
    to 2, 2 to 3
)
4th (
    to 1, 1 to 3, 3 to 4
    to 1, 1 to 2, 2 to 3, 3 to 4
    to 2, 2 to 3, 3 to 4
    

    to 1, 1 to 2, 2 to 4
    to 2, 2 to 4
)
5th (
    to 1, 1 to 2, 2 to 3, 3 to 4, 4 to 5 
    to 2, 2 to 3, 3 to 4, 4 to 5 
    to 1, 1 to 3, 3 to 4, 4 to 5 

    to 1, 1 to 2, 2 to 4, 4 to 5 
    to 2, 2 to 4, 4 to 5 
)
'''

if(__name__ == "__main__"):
    n = 3
    numWays = Solution.solve(n)
    print(f"To Reach {n} stairs there are {numWays} ways")

    n = 4
    numWays = Solution.solve(n)
    print(f"To Reach {n} stairs there are {numWays} ways")