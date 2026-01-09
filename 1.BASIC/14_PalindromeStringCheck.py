## Using While Loop
def func(s):
    left = 0
    right = len(s)-1
    
    while left <= right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

print(func("mom"))

## Using Recursion

def func(s,left,right):
    if left >= right:
        return True
    if s[left] != s[right]:
        return False
    return func(s,left+1,right-1)

print(func("abcd",0,3))