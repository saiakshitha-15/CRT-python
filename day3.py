# for i in range(1, 9):
#     if 8 % i == 0:
#         print(i)

n = int(input("Enter a number: "))
# count = 0
# for i in range(1, n + 1):
#     if n % i == 0:
#         count += 1
# if count == 2:
#     print("Prime Number")
# else:
#     print("Not a Prime Number")

#     #optimal
# if n < 2:
#     print("not a prime")
# else:
#     for i in range(2,int(n**0.5)+1):
#         if n%i==0:
#             print("not a prime")
#             break
#     else:
#             print("prime")

# reverse = 0
# temp = n
# while temp> 0:
#      n = temp % 10
#      reverse = reverse *10 + n 
#      temp = temp//10
# print(reverse)

# sum = 0
# for i in range(1,n):
#     if n % i == 0:
#        sum = sum+i
# if sum == n:
#    print("yes") //perfecr number
# else:
#     print("no")  


temp = n
count = 0
while temp > 0:
    count = count + 1
    temp = temp // 10
temp = n
sum = 0
while temp > 0:
    rem = temp % 10
    sum = sum + rem ** count
    temp = temp // 10
if sum == n:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")