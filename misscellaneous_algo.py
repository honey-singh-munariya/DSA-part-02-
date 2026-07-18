def  find(givennum):
    slow = givennum[0]
    fast = givennum[givennum[0]]
    while slow != fast:
        slow = givennum[slow]
        fast = givennum[givennum[fast]]

    slow = 0

    while slow != fast:
        slow = givennum[slow]
        fast = givennum[fast]

    return slow
givennum = [1,2,3,1,1,]
print(find(givennum))