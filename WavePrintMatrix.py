class WavePrintMatrix:
    @staticmethod
    def printMatrix(mtx):
        reslt = ""
        rows, cols = len(mtx), len(mtx[0])
        print(rows, cols)

        i = 0 #row
        j = 0 #col
        while j < cols:
            if(j&1==0):
                i = 0
                while i < rows:
                    reslt = reslt + str(mtx[i][j]) + ","
                    i = i + 1
            else:
                i = rows -1
                while i >= 0:
                    reslt = reslt + str(mtx[i][j]) + ","
                    i = i - 1
            j = j + 1

        return reslt


# Test the class
if __name__ == "__main__":
    # Test case 1: Small Arrays
    mtx = [[1, 5,  9, 13],
            [2, 6, 10, 14],
            [3, 7, 11, 15],
            [4, 8, 12, 16]]
    #expected output is 1,2,3,4,8,7,6,5,9,10,11,12,16,15,14,13

    print(WavePrintMatrix.printMatrix(mtx))



