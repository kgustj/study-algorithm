# n = int(input())

def factorial(n):
    result = 1
    if n > 0 :
        result = n * factorial(n-1)
    return result

print(factorial(10))
print(factorial(0))
# 0! == 1

# 10 - 1 팩토리얼