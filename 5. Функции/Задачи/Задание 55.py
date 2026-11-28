def is_armstrong(n):
    if n<=0:
        return False
    kd=n
    d=0
    while kd>0:
        d+=1
        kd= kd//10
    kd=n
    all=0
    while kd>0:
        all= all+(kd%10)**d
        kd=kd//10
    if all==n:
        return True

a=int(input())
b=int(input())
for i in range(a,b+1):
    if is_armstrong(i):
        print(i, end=' ')
else:
    print("Нет чисел Армстронга")