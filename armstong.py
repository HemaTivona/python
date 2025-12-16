def armstrong(n):
    s = str(n)                     # convert number → string
    power = len(s)                 # count digits
    total = sum(int(d)**power for d in s)

    if total == n:
        print("Armstrong number")
    else:
        print("Not Armstrong")


armstrong(153)
