def hcf(n1,n2):
    while(n2 != 0):
      n1 , n2= n2 , n1%n2
    return n1
print(hcf(16,40))
def lcm(a, b):
    return (a * b) // hcf(a, b)
