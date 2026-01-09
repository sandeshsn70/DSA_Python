## Remove Duplicates From Sorted Array (Bruteforce solution)

def RemoveDuplicates(nums):
    n = len(nums)
    freq_map = {}
    for i in range(0,n):
        freq_map[nums[i]] = 0
    j = 0
    for k in freq_map:
        nums[j] = k
        j+=1
    return freq_map

nums = [10,10,20,20,20,30,30,30,30,40,45,50]
print(RemoveDuplicates(nums))

## Remove Duplicates From Sorted Array (Optimal solution)

def Remove_Duplicates(nums):
    n = len(nums)
    if n == 1:
        return 1
    i=0
    j=i+1
    while j<n:
        if nums[j] != nums[i]:
            i+=1
            nums[i],nums[j] = nums[j],nums[i]
        j+=1
    return i+1

nums = [10,10,20,20,20,30,30,30,30,40,45,50]
print(Remove_Duplicates(nums))