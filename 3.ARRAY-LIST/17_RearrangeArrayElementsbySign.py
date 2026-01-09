##Leetcode - 2149
## Bruteforce solution
def rearrangeArray(nums):
    n=len(nums)
    pos = []
    neg = []
    for i in range(0,n):
        if nums[i]>0:
            pos.append(nums[i])
        else:
            neg.append(nums[i])
    for i in range(0,len(pos)):
        nums[2*i] = pos[i]
        nums[(2*i)+1] = neg[i]
    return nums

nums = [-2,2,1,9,-3,-4]
print(rearrangeArray(nums))

## Optimal solution
def rearrangeArray(nums):
    n=len(nums)
    result = [0]*n
    pos_index, neg_index = 0,1
    for i in range(0,n):
        if nums[i]>=0:
            result[pos_index] = nums[i]
            pos_index += 2
        else:
            result[neg_index] = nums[i]
            neg_index += 2
    return result 

nums = [-2,2,1,9,-3,-4]
print(rearrangeArray(nums))