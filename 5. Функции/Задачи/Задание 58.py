def max_digit(n):
    if n<10:
        return n
    return max(n% 10, max_digit(n//10))
n=int(input())
print(max_digit(n))
        