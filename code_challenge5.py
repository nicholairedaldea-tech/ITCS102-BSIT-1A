for x in range (5):
    for y in range (5):
        if x + y == 4 or x==y:
            print('*', end=" ")
        else:
            print(' ', end=" ")
    print()

s= int(input('Enter Size: '))
for x in range (s):
    for y in range (s):
        if x + y == s -1 or x==y:
            print('*', end=' ')
        else:
            print(' ', end=" ")
    print()