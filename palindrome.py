def pal(str):
    empty=""
    store=empty.join(reversed(str))
    if store==str:
        print("yes")
    else:
        print("no")
pal("none") # string slicing