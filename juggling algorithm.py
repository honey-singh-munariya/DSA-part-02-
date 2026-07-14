# jugling algorithm is used for to rotate the array
# We can also do it by using slicing method but we do not do it, becaus of the time complaxity and space complexity.
# we would use the math's gcd module to write code for juggling algorith

from math import gcd

def rotate(array, d):
    n = len(array)
    gcdval = gcd(n, d%n)

    for i in range(gcdval):
        temp = array[i]
        j = i
        while True:
            k = (j-d)%n
            if k == i:
                break

            array[j] = array[k]
            j = k
        array[j] = temp

    return array

array = [1,2,3,4,5,6,7,8,]

print(rotate(array, 2))



# Now I'm writing the same code again just to remember for th elong term.
from math import gcd

def rotate(arr, d):

    n = len(arr)
    gcdval = gcd(n, d%n)

    for i in range(gcdval):
        temp = arr[i]
        j = i
        while True:
            k = (j-d)%n
            if k == i:
                break


            arr[j] = arr[k]
            j = k
        arr[j] = temp

    return arr

arr = [1,2,3,4,5,6,7,8]
print(rotate(arr, 5))




































































