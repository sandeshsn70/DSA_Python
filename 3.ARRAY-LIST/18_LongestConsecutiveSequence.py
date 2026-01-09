## Leetcode - 128

## Bruteforce Solution

def longestConsecutive(nums):
    n = len(nums)
    max_count = 0
    for i in range(0,n):
        num = nums[i]
        count = 1
        while num+1 in nums:
            count += 1
            num = num+1
        max_count = max(max_count,count)
    return max_count

nums = [2,2,1,9,3,4]
print(longestConsecutive(nums))

## Better Solution

def longestConsecutive(nums):
    n=len(nums)
    nums.sort()
    count = 0
    last_smaller = ("-inf")
    longest = 0
    
    for i in range(0,n):
        num = nums[i]
        if num-1 == last_smaller:
            count+=1
            last_smaller = num
        elif num != last_smaller:
            count = 1 
            last_smaller = num
        longest = max(longest,count)
    return longest

nums = [2,2,1,9,3,4,5]
print(longestConsecutive(nums))

## Optimal Solution

def longestConsecutive(nums):
    n=len(nums)
    my_set = set()
    longest = 0
    
    for i in range(0,n):
        my_set.add(nums[i])
        
    for num in my_set:
        if num-1 not in my_set:
            x=num
            count=1
            while x+1 in my_set:
                count+=1
                x+=1
            longest = max(longest,count)
    return longest 

nums = [2,2,1,9,3,4,5,6]
print(longestConsecutive(nums))