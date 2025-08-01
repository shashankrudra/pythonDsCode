class SpiralPrintMatrix:
    @staticmethod
    def printMatrix(mtx):
        reslt = ""
        rows, cols = len(mtx), len(mtx[0])
        print(rows, cols)

        boundaryRows = rows
        boundaryCols = cols

        elCount = rows*cols
        i = 0 #row
        j = 0 #col
        while elCount > 0:
            while j < boundaryCols:
                reslt = reslt + str(mtx[i][j]) + ","
                elCount = elCount - 1
                j = j + 1
            j = j - 1
            i = i + 1
            while i < boundaryRows:
                reslt = reslt + str(mtx[i][j]) + ","
                elCount = elCount - 1
                i = i + 1
            j = j - 1
            i = i - 1
            while j >= 0:
                reslt = reslt + str(mtx[i][j]) + ","
                elCount = elCount - 1
                j = j - 1
            j = j + 1
            i = i - 1
            while i > 0:
                reslt = reslt + str(mtx[i][j]) + ","
                elCount = elCount - 1
                i = i - 1
            j = j + 1
            i = i + 1
            while j < boundaryCols-1:
                reslt = reslt + str(mtx[i][j]) + ","
                elCount = elCount - 1
                j = j + 1
            j = j - 1
            i = i + 1
            while i < boundaryRows - 1:
                reslt = reslt + str(mtx[i][j]) + ","
                elCount = elCount - 1
                i = i + 1
            i = i - 1
            j = j - 1
            while j >= 1:
                reslt = reslt + str(mtx[i][j]) + ","
                elCount = elCount - 1
                j = j - 1
        return reslt


# Test the class
if __name__ == "__main__":
    # Test case 1: Small Arrays
    mtx = [[1, 5,  9, 13],
            [2, 6, 10, 14],
            [3, 7, 11, 15],
            [4, 8, 12, 16]]
    #expected output is 1,5,9,13,14,15,16,12,8,4,3,2,6,10,11,7

    print(SpiralPrintMatrix.printMatrix(mtx))



