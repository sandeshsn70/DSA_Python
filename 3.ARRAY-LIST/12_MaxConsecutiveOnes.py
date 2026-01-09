## Leetcode - 485

def func(nums):
    count = 0
    max_count = 0
    n = len(nums)
    
    for i in range(0,n):
        if nums[i]==1:
            count+=1
        else:
            max_count = max(max_count,count)
            count = 0
    return max(max_count,count)

nums = [2,51,1,1,1,6,9,1,0,-10,55,22,1,1,1,1,1]
print(func(nums))