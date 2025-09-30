'''# two sum leetcode question
#navie approach
def twoSum(nums,t):
    n = len(nums)
    for i in range(0,n):# TC - O(N^2)
        for j in range(i+1,n):
            if nums[i] + nums[j] == t:
                return [i,j]
print(twoSum([1,2,3,1,4],7))

#optimal using dict
def two(nums,t):
        d = {}# SC - O(N)
        n = len(nums)
        for a in range(0,n):#TC - O(N)
            b = t - nums[a]
            if b in d:
                return [a,d[b]]
            else:
                d[nums[a]] = a
print(two([1,2,3,1,4],7))

#using sorted array and two pointer
def twoS(nums,t):
    n = len(nums)
    low = 0
    high = n - 1
    while low < high:#TC - O(logN)
        s = nums[low] + nums[high]
        if s == t:
            return True
        elif s > t:
            high -= 1
        else:
            low += 1
    return False
print(twoS([1,2,3,1,4],7))'''

#3Sum leetcode problem
#navie approach
'''def Sum_three(nums):
    n = len(nums)
    triplet = set()
    for i in range(0,n-2):
        for j in range(i+1,n-1):
            for k in range(j+1,n):
                if nums[i]+nums[j]+nums[k] == 0:
                    temp = [nums[i],nums[j],nums[k]]
                    temp.sort()
                    triplet.add(tuple(temp))

    res = []
    for t in triplet:
        res.append(list(t))
    return res
print(Sum_three([3,2,0,1,-1]))

#optimal
def three_Sum(nums):
    n = len(nums)
    triplet_Sum = set()
    for i in range(0,n-1):# TC : O(N^2)
        hashmap = [] #SC : O(N)
        for j in range(i+1,n):
            k = -(nums[i]+nums[j])
            if k in hashmap:
                temp = [nums[i],nums[j],k]
                temp.sort()
                triplet_Sum.add(tuple(temp))
            hashmap.append(nums[j])
    ans = []
    for t in triplet_Sum:
        ans.append(list(t))
    return ans
print(three_Sum([3,2,0,1,-1]))

#three pointer
def three_S(nums):
    n = len(nums)
    ans = []
    for i in range(0,n):#TC : O(logN)
        if i > 0 and nums[i] == nums[i-1]:
            continue
        j = i + 1
        k = n - 1
        while j < k:
            Sum = nums[i] + nums[j] + nums[k]
            if Sum == 0:
                temp = [nums[i],nums[j],nums[k]]
                ans.append(temp)
                j += 1
                k -= 1
                while(j<k and nums[j]==nums[j-1]):
                    j += 1
                while(j<k and nums[k]==nums[k+1]):
                    k -= 1
            elif Sum < 0:
                j += 1
            else:
                k -= 1
    return ans
print(three_S([3,2,0,1,-1]))'''

#majorty element
'''def major(nums):
    d = {}
    n = len(nums)
    for i in nums:
        if i in d:
            d[i] += 1
            #if d[i] > n//2:
                #return i
        else:
            d[i] = 1

    for key,value in d.items():
        if value > n//2:
            return key

print(major([3,1,1,1,2]))'''

'''def major(nums):
    d = {}
    n = len(nums)
    for i in nums:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    a = []
    for key,value in d.items():
        if value > n//3:
            a.append(key)
    return a

print(major([2,1]))'''

