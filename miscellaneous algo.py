def solve(givennums):
    repating =-1
    missing = -1
    currsum = 0
    totalsum =( len(givennums)* (len(givennums)+1)//2)
    for i in range(len(givennums)):
        if givennums[abs(givennums[i])-1] < 0:
            repating = abs(givennums[i])

        givennums[abs(givennums[i]) -1] *= -1
        currsum+= abs(givennums[i])
    missing = totalsum-(currsum-repating)
    print(repating," ", missing)

givennums = [1,2,3,4,1]
solve(givennums)