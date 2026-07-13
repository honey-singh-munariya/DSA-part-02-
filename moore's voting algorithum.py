# Welcome back to our new file and in this file we would be learning about the Moore's voting algorithum.
# moore's voting algorithum:- we have to find the most majorty number in the array and the time complaxity should be O(n)
def majortyele(givennum):
    majortyElement = -1
    count = 0

    for i in givennum:
        if count == 0:
            majortyElement = i
            count = 1
        else:
            if majortyElement == i:
                count += 1
            else:
                count -= 1

    for i in givennum:
        if majortyElement==i:
            count+= 1
        
    if count > len(givennum)//2:
        return majortyElement
    
    return -1
    
givennum = [1,3,3,3,4]

print(majortyele(givennum))