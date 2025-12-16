def fibo(n):
    a=1
    b=1
    for i in range(n):
        print(a)
        temp=a+b
        a=b
        b=temp
fibo(5)


def fibo(n):
    a=1
    b=1
    
    if n==1 or n==2:
        return 1
        
    for i in range(3,n+1):
        temp=a+b
        a=b
        b=temp
    return b
        
print(fibo(10))


li=[0,1]
n=5
for i in range(1,n):
    li.append(li[-1]+li[-2])
print(li)

#0, 1, 1, 2, 3, 5, 8