# this is how we use kadanealgo in 2d form and find the max number


import sys
matrix = [[3,8,9,1,3],[-4,-1,1,7,-6],[-2,-3,8,1,-1]]

n = len(matrix) # this is for len of rows. 
m = len(matrix[0]) # This is for len of column.

def kadanealgo(givenNum):
    start = 0
    end = 0
    currsum = 0
    maxsum = -sys.maxsize - 1
    n =  len(givenNum)
    while end < n:
        while currsum < 0:
            currsum -= givenNum[start]
            start += 1
        currsum += givenNum[end]
        end += 1
        maxsum = max(maxsum, currsum)
    return maxsum

ans = -sys.maxsize -1


for i in range(m):
    temp =[]
    for j in range(n):
        temp.append(matrix[j][i])

    ans = max(ans, kadanealgo(temp))
    for j in range(i+1, m):
        for k in range(n):
            temp[k] += matrix[k][j]
        ans = max(ans, kadanealgo(temp))

print(ans)
print(ans)