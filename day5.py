# n = int(input())
# integer_list = map(int, input().split())
# t = tuple(integer_list)
# print(hash(t))
# a = int(input())
# if(a ^ 1) > a:
#     print("even")
# else:
#     print("odd")
# n th position 
# num = 35
# n = 5
# bit = (num>>n)&1
# print(bit)

# num = 24
# n = 3
# print(num & (~(1 << n)))
# # toggle the nth position to 0 or 1 
# num = 24
# n = 3
# # bit = (1<<n)^num 
# # print(bit)
# bit = (1<<2)^num 
# print(bit)


# a = [6,2,4]
# a.insert(0,1)
# a.index(4)
# a.append(12)
# a.sort()
# sorted(a)
# print(a)
# a = [ ]
# num = 4
# for i in range(1,num+1):
#     b = int(input())
#     a.append(b)

num = 2
a = num&1
if (a==0):
    print("yes")
else:
    print("no")


num = 25
n = 3
print(num&(1<<n))
print(num&~(1<<n))
print(num^(1<<n))
