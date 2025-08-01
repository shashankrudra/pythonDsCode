class SolutionCoinProblem:
    def solveCoin(self, coins, amount, coinIdenx):

        if coinIdenx >= len(coins) or amount <= 0:
            return 0

        way1 = 1 + self.solveCoin(coins, amount-coins[coinIdenx], coinIdenx+1)

        way2 = 1 + self.solveCoin(coins, amount, coinIdenx+1)

        return min(way1, way2)



if __name__ == "__main__":
    coins = [6,8,5]
    amount = 11
    sol = SolutionCoinProblem()
    numWays = sol.solveCoin(coins, amount,0)
    print(f"number of ways: {numWays}")
