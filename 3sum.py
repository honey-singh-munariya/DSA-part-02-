# this is for the 3Sum methods.

def solve(givenum, target):
    temp = givenum.copy()
    givenum.sort()
    n = len(givenum)

    for k in range(n):
        temptarget = target - givenum[k]
        start, end = 0, n - 1

        while start < end:
            if start == k:   # skip the same element
                start += 1
                continue
            if end == k:     # skip the same element
                end -= 1
                continue

            Currsum = givenum[start] + givenum[end]

            if Currsum == temptarget:
                ans = []
                for i in range(len(temp)):
                    if temp[i] in (givenum[start], givenum[end], givenum[k]):
                        ans.append(i)
                return ans

            if Currsum > temptarget:
                end -= 1
            else:
                start += 1

    return -1


# Example
givenum = [2, 1, 7, 4, 9]
print(solve(givenum, 10))   # Output: indices of numbers that sum to 10
