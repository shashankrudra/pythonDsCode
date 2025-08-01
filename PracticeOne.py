
class PracticeOne:
    def findDuplicate(nums):
        numSet = set()
        for num in nums:
            if(numSet.add(num) == False):
               return num
        0

if (__name__ == "__main__"):
    nums = [1,4,5,6,7,9]
    pOne = PracticeOne()
    duplicate = pOne.findDuplicate(nums)
    print(duplicate)