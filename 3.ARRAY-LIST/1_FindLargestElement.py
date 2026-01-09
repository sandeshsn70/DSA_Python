## Method - 1

def func(nums):
    largest = nums[0]
    n = len(nums)
    for i in range(0,n):
        largest = max(largest,nums[i])
    return largest

nums = [2,5,6,9,1,0,-10,55,22,1]
print(func(nums))

## Method - 2

def func(nums):
    largest = nums[0]
    n = len(nums)
    for i in range(0,n):
        if nums[i]>largest:
            largest = nums[i]
    return largest
            
nums = [2,5,6,9,1,0,-10,55,22,1]
print(func(nums))

## Method - 3

def func(nums):
    largest = float("-inf")
    n = len(nums)
    for i in range(0,n):
        largest = max(largest,nums[i])
    return largest
    
nums = [2,5,6,9,1,0,-10,55,22,1]
print(func(nums))