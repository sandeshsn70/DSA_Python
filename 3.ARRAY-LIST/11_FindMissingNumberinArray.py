## Leetcode - 268

def func(nums):
    n = len(nums)
    for i in range(0,n+1):
        if i not in nums:
            return i
        
def func2(nums):
    n = len(nums)
    freq = {}
    
    for i in range(0,n+1):
        freq[i] = 0
        
    for num in nums:
        freq[num] = 1
        
    for k,v in freq.items():
        if v==0:
            return k
        
nums = [2,5,6,4,3,0]
print(func2(nums))
