def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    res = 0
    for i in range(len(a)):
        sub = a[i] - b[i]
        res += sub **2
        
    return res**0.5

