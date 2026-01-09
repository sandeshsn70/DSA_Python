def LinearSearch(nums,target):
    n = len(nums)
    for i in range(0,n):
        if nums[i]==target:
            return i
    return -1

nums = [2,5,6,9,1,0,-10,55,22,1]
print(LinearSearch(nums,9))