## Fibonacci number using recursion

def func(n):
    if n == 0 or n ==1:
        return n
    return func(n-1) + func(n-2)

print("The Fibonacci Number is : ",func(10))

## Fibonacci Series for a Number

def func(n):
    if n == 0 or n ==1:
        return n
    return func(n-1) + func(n-2)

n = 10
print("The Fibonacci series is : ")
for i in range(n):
    print(func(i), end="")
        