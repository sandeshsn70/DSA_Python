def isPalindrome(num):
    n = num
    result = 0
    while num > 0:
        lastDigit = num % 10
        result = (result*10) + lastDigit
        num = num  // 10
    return n == result

print(isPalindrome(100))