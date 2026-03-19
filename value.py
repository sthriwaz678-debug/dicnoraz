test= {'a': 2, 'b': 2, 'c': 2, 'd': 2, 'e': 2, 'f': 2, 'g': 2, 'h': 2, 'i': 2, 'j': 3}
res = 0
for value in test.values():
    if value == 2:
        res = res + 1
    
print("frequency of 2 is " + str(res))
