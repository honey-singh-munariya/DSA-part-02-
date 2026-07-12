import sys
matrix = [[3,8,9,1,3],[-4,-1,1,7,-6],[-2,-3,8,1,-1]]

n =  len(matrix) # len of row
m = len(matrix[0]) # len of column

def kadanaalgo(givennum): 
    start = 0
    end = 0
    currsum = 0
    maxsum = -sys.maxsize-1
    n = len(givennum)

    while end < n:
        while currsum <  0:
            currsum -= givennum[start]
            start += 1
        currsum += givennum[end]
        end += 1
        maxsum = max(maxsum, currsum)
    return maxsum

ans = -sys.maxsize - 1

for i in range(m):
    temp = []
    for j in range(n):
        temp.append(matrix[j][i])

    ans = max(ans, kadanaalgo(temp))
    for j in range(i+1, m):
        for k in range(n):
            temp[k] += matrix[k][j]
        ans = max(ans, kadanaalgo(temp))

print(ans)



# # best and working way
# import sys

# matrix = [[3,8,9,1,3],
#           [-4,-1,1,7,-6],
#           [-2,-3,8,1,-1]]

# n = len(matrix)
# m = len(matrix[0])

# def kadanaalgo(givennum):
#     start = 0
#     end = 0
#     currsum = 0
#     maxsum = -sys.maxsize - 1
#     n = len(givennum)

#     while end < n:
#         currsum += givennum[end]

#         # if current sum is worse than starting fresh, reset
#         if currsum < 0:
#             currsum = 0
#             start = end + 1

#         maxsum = max(maxsum, currsum)
#         end += 1

#     return maxsum

# ans = -sys.maxsize - 1

# for i in range(m):
#     temp = []
#     for j in range(n):
#         temp.append(matrix[j][i])
        
#     ans = max(ans, kadanaalgo(temp))
#     for j in range(i+1, m):
#         for k in range(n):
#             temp[k] += matrix[k][j]
#         ans = max(ans, kadanaalgo(temp))

# print("Maximum sum submatrix:", ans)
