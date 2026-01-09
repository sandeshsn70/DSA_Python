## Using In-Build function Solution

def SecondLargest(nums):
    nums.sort()
    return nums[-2]
    
nums=[9,8,7,6,55,23,12]
print(SecondLargest(nums))

## Better Solution

def Second_Largest(nums):
    n = len(nums)
    largest = float("-inf")
    sec_largest = float("-inf")
    for i in range(0,n):
        largest = max(largest,nums[i])
    for i in range(0,n):
        if nums[i] > sec_largest and nums[i] != largest:
            sec_largest = nums[i]
    return sec_largest

nums=[9,8,7,6,55,23,12]
print(Second_Largest(nums))

## Optimal Solution

def Secondlargest(nums):
    largest = float("-inf")
    sec_largest = float("-inf")
    n = len(nums)

    for i in range(0,n):
        if nums[i] > largest:
            sec_largest = largest
            largest = nums[i]
            
        elif nums[i] > sec_largest and nums[i] != largest:
            sec_largest = nums[i]
    return sec_largest

nums=[9,8,7,6,55,23,12]
print(Secondlargest(nums))