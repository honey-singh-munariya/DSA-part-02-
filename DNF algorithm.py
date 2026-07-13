# Duthch national algorithm 
# In this algorithm there is a arrey which is divided into four parts.
# first parts contaning zero.
# Second part is contaning one.
# the third part is unknown
# last and fourt part is contaning 

def dnfalgorithm(givennum):
    n = len(givennum)
    low = 0
    mid = 0
    high = n - 1

    while mid <= high:
        if givennum[mid] == 0:
            givennum[low], givennum[mid] = givennum[mid], givennum[low]
            low += 1
            mid += 1

        elif givennum[mid] == 1:
            mid += 1

        else:
            givennum[high], givennum[mid] = givennum[mid], givennum[high]
            high -= 1
    return givennum

givennum = [0,1,2,0,2,1,0,2,1]
print(dnfalgorithm(givennum))

# this is how we use the dnf algorithum in our python programming. 








