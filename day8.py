# n = {1,2,3,4}
# n.add(4)
# n.remove(2)
# n.discard(2)
# n.pop()
# print(min(n))
# print(sum(n))
# print(*n)
# num = 1
# for x in n:
#     num = num * x
# print(num) 

# d_g = {"s","k","r","h"}
# I_g = {"k","m","s","l","j"}
# a = d_g.intersection(I_g)
# for i in a:
#     print (i)

# y_e = {"Milage","Speed","comfort","Service"}
# b_e = {"Speed","Style","comfort"}
# a = y_e.difference(b_e)
# count = 0
# for i in a:
#     print(i)
#     count = count+1
# print(count)
# print(b_e.difference(y_e))

# print({"ABCDE"}-{"ABC"})

# for x in a:
#     if a not in "AEIOU":
#         print(a)

# a = {"ABCDE", "AEIOUK", "RSTU"}
# result = set()
# for x in a:
#     s = ""
#     for ch in x:
#         if ch not in "AEIOU":
#             s = s + ch
#     result.add(s)
# print(result)

# tup1 = (1) 
# tup2 = (3, 4) 
# tup1 += 5
# print(tup1)


# s = 'geeks' 
# a, b, c, d, e = s 
# b = c = '*'
# s = (a, b, c, d, e) 
# print(s)
# tup = (2e-04, True, False, 8, 1.001, True)
# val = 0
# for x in tup:
#     val += int(x)
# print(val)
# d = {1:3,2:2,3:4}
'''for i in d.items():
    print(i)
for i in d.keys():
    print(i,end="")
for i in d.values():
    print(i,end="")'''
    
# for i,j in d.items():
#     print(i,j)
    
# a = {1:4,2:3,3:4,4:1}
# sum = 0
# for i in a.values():
#     sum = sum+i
# print(sum)

# prod = 1
# for i in a.keys():
#     prod = prod*i
# print(prod)
# print(max(a.values()))#

# s = "abaaabc"
# count = 1
# result=""
# for i in range(len(s)-1):
#     if s[i] == s[i+1]:
#         count = count+1
#     else:
#         result = result +s[i]+str(count)
#         count = 1
# result = result + s[-1]+str(count)
# print(result)

# n = [1,4,6,8,5,7]
# a = []
# for i in n:
#     if i%2 != 0:
#         a.append(i)
# for i in n:
#     if i%2==0:
#         a.append(i)
# print(a)


# primes numbers which has highest count 
'''a = [1,1,3,5,7,7,9,9,9,1]
# print(a.count(1))
primes = []
for num in a:
    if num > 1:
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
print(primes)
max= 0
op = 0
for i in primes:
    count = primes.count(i)
    if count>max:
        max = count
        op = i
print(op)'''

# Rotation of the list 
'''n = list(map(int, input().split()))
r = int(input())
for i in range(r):
    temp = n[-1]
    for j in range(len(n)-2, -1, -1):
        n[j+1] = n[j]
    n[0] = temp
print(n)'''

# n = list(map(int, input().split()))
# ans = []
# for i in range(len(n)):
#     left = sum(n[:i])
#     right = sum(n[i+1:])
#     value = abs(left-right)
#     ans.append(value)
# print(ans) 

# a = "abbbaababba"
# k = 3
# count = 0
# # window = a[::k]
# for i in range(len(a)-k+1):
#     window = a[i:i+k]
#     if window == window[::-1]:
#         count = count+1
# print(count)

# arr = [1,2,4,9,8,7,3,2]
# k = 4
# window = sum(arr[:k])
# maxi = window
# for i in range(k,len(arr)):
#     window = window - arr[i-k]+arr[i]
#     maxi = max(maxi,window)
# print(maxi)

l = [1,2,3,4]
if 3 in l:
        print("found")
else:
        print("no")



nums = [1,0,1,1,0,1,2]
target = 1
first = nums.index(target)
last = len(nums) - 1 - nums[::-1].index(target)
if target in nums:     
        print(first,last)
else:
    print(-1)
