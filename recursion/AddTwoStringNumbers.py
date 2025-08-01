class AddTwoStringNumbers:
    def add(self, str1, str2, carryOver, sumStr):
        n1 = len(str1)
        n2 = len(str2)

        sum = 0
        if n1>0 and n2>0:
            sum = int(str1[n1-1]) + int(str2[n2-1]) + carryOver
        elif n1>0:
            sum = int(str1[n1 - 1]) + carryOver
        elif n2>0:
            sum = int(str2[n2 - 1]) + carryOver
        else:
            return

        carryOver = sum//10
        d1 = sum%10
        sumStr.append(d1)

        self.add(str1[:n1-1],str2[:n2-1], carryOver, sumStr)
        return

if __name__ ==  "__main__":
    str1 = "1234"
    str2 = "3241"

    sumStr = list()
    AddTwoStringNumbers().add(list(str1), list(str2), 0, sumStr)
    sumStr.reverse()
    strRev = "".join(str(x) for x in sumStr)
    print(f"sum of {str1} and {str2} is {str(strRev)}")