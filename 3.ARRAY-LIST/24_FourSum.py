## Leetcode - 18

## Bruteforce solution

def fourSum(nums):
    n = len(nums)
    my_set = set()
    if n<4:
        return []
    for i in range(0,n):
        for j in range(i+1,n):
            for k in range(j+1,n):
                for l in range(k+1,n):
                    if nums[i]+nums[j]+nums[k]+nums[l] == target:
                        temp = [nums[i],nums[j],nums[k],nums[l]]
                        temp.sort()
                        my_set.add(tuple(temp))
    return [list(ans) for ans in my_set]

nums = [-2,2,1,9,-3,-4]
target = 10
print(fourSum(nums))

## Better Solution


            