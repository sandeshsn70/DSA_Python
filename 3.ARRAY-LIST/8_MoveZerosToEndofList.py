## Leetcode 283

## Optimal Solution

def Move(nums):
    if len(nums) == 1:
        return
    
    i=0
    
    while i < len(nums):
        if nums[i] == 0:
            break
        i+=1
    
    if i == len(nums):
        return 
    
    j=i+1
    
    while j<len(nums):
        if nums[j] != 0:
            nums[i],nums[j] = nums[j],nums[i]
            i+=1
        j+=1 
    return nums
        
nums = [2,5,6,9,1,0,-10,55,22,1]
print(Move(nums))

## Bruteforce Solution

def Move2(nums):
    n = len(nums)
    temp = []
    
    for i in range(0,n):
        if nums[i] != 0:
            temp.append(nums[i])
            
    nz = len(temp)
    
    for i in range(0,nz):
        nums[i] = temp[i]
        
    for i in range(nz,n):
        nums[i] = 0
    
    return nums

nums = [2,5,6,9,1,0,-10,55,22,1]
print(Move2(nums))