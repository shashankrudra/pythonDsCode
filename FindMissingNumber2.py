class FindMissingNumber2:

  def swapLocal(self, arr, i, j):
    t = arr[i]
    arr[i] = arr[j]
    arr[j] = t


  def findMissingNumber(self, arr):
    resArr = []
    i = 0
    while i < len(arr)-1:
      idx = arr[i]-1
      # we are taking idx - since we know the number and want to send it to rite place
      # if we try to bring i+1 at arr[i] we don't know where is or not i+1 in the array
      if(arr[i] != arr[idx]):
        self.swapLocal(arr,i,idx)
      else:
        i=i+1

    foundRes = False
    for iNum, num in enumerate(arr):
      if(num != iNum+1):
        resArr.append(iNum+1)
        foundRes = True

    if(not foundRes):
      resArr.append(-1)

    return resArr

sol = FindMissingNumber2()
arr = [1,3,4,3,5]
print(sol.findMissingNumber(arr))

arr = [1,2,4,3,5]
print(sol.findMissingNumber(arr))

arr = [1,2,2,2,2,4]
print(sol.findMissingNumber(arr))
