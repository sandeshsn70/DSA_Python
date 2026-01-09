## Leetcode - 1

## Bruteforce Solution
def func(nums,target):
    n = len(nums)
    for i in range(0,n):
        for j in range(i+1,n):
            if nums[i] + nums[j] == target:
                return [i,j]
            
nums = [2,5,6,9,1,0,-10,55,22,1]
print(func(nums,15))

## Optimal solution
def func2(nums,target):
    n = len(nums)
    hash_map = {}
    for i in range(0,n):
        remaining = target - nums[i]
        if remaining in hash_map:
            return [hash_map[remaining],i]
        hash_map[nums[i]] = i
        
nums = [2,5,6,9,1,0,-10,55,22,1]
print(func2(nums,15))