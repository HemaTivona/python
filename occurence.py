def occurence(lst):
    freq={}
    
    for num in lst:
        freq[num]=freq.get(num,0)+1
    
    return freq
    
print(occurence([2,4,2,4,4,4]))