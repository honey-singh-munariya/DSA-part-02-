# in this file we have solved the problem 2sum 


def solve(givenum, target):
    temp = givenum.copy()
    givenum.sort()
    start = 0
    end = len(givenum)-1

    while start < end:
        Currsum = givenum[start] +givenum[end]
        if Currsum == target:
            ans = []
            for i in range(len(temp)):
                if givenum[start] == temp[i] or givenum[end] == temp[i]:
                    ans.append(i)
            return ans
        
        if Currsum > target:
            end -= 1
        else:
            start += 1

    return -1
    
givenum = [2,5,7,4,9]

print(solve(givenum , 7))

     

