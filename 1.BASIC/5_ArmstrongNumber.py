def isArmstrong(num):
    n = num
    nod = len(str(num))
    total = 0
    while num > 0:
        lastDigit = num % 10
        total = total + (lastDigit**nod)
        num = num // 10
    return total == n

print(isArmstrong(153))