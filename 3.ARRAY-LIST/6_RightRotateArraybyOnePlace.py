## Right Rotate an Array by One Place

def RightRotate(nums):
    n=len(nums)
    nums[:] = [nums[-1]] + nums[0:n-1]
    return nums

nums = [2,5,6,9,1,0,-10,55,22,1]
print(RightRotate(nums))

## Right Rotate an Array by One Place (Method 2 )

def RightRotate(nums):
    n=len(nums)
    nums[:] = [nums[-1]] + nums[0:n-1]
    return nums

nums = [2,5,6,9,1,0,-10,55,22,1]
print(RightRotate(nums))

## Right Rotate an Array by One Place (Optimal solution)

def RightRotate(nums):
    n = len(nums)
    temp = nums[n-1]
    for i in range(n-2,-1,-1):
        nums[i+1] = nums[i]
    nums[0] = temp
    return nums
    
nums = [2,5,6,9,1,0,-10,55,22,1]
print(RightRotate(nums))

