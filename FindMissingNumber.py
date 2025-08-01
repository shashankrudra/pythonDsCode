class FindMissingNumber:

#marking elements as visited

  def findMissingNumber(self, arr):
    resArr = []
    for num in arr:
      idx = abs(num)
      if(arr[idx-1] > 0):
        arr[idx-1] = arr[idx-1] * -1

    print(arr)
    foundRes = False
    for i in range(0,len(arr)):
      if arr[i] > 0:
        resArr.append(i+1)
        foundRes = True

    if(not foundRes):
      resArr.append(-1)

    return resArr


sol = FindMissingNumber()

arr = [1,3,5,3,4]
print(sol.findMissingNumber(arr))

arr = [1,3,4,3,5]
print(sol.findMissingNumber(arr))

arr = [1,2,4,3,5]
print(sol.findMissingNumber(arr))


arr = [1,2,2,2,2,4]
print(sol.findMissingNumber(arr))

arr = [1,2,2,2,2,2]
print(sol.findMissingNumber(arr))


arr = [2,2,2,2,2,2]
print(sol.findMissingNumber(arr))
