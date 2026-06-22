# def temp_fah(fah):
#     return (fah-32)*5/9
# print(temp_fah(25))

# def addition():
#     n = int(input())
#     m = int(input())
#     c = n+m
#     print(c)
# addition()

# NO PARAMETER PASSING NO RETURN 
'''def average():
    a = int(input())
    b = int(input())
    c = int(input())
    d = (a+b+c)/3
    print(d)
average()'''

#  NO PARAMETER PASSING , RETURN
'''def average():
      a = int(input())
      b = int(input())
      c = int(input())
      d = (a+b+c)/3
      return(d)
e = average()
print(e)'''

#  PARAMETER PASSING , NO RETURN
'''def average(a,b,c):
      d = (a+b+c)/3
      return d
a = int(input())
b = int(input())
c = int(input())
e = average(a,b,c)
print(e)'''

#PARAMETER PASSING , RETURN
'''def average():
    a = int(input())
    b = int(input())
    c = int(input())
    d = (a + b + c) / 3
    return d

print(average())'''


# def prime(s,e):
#     for n in range(s, e):
#         count = 0
#         for i in range(1, n + 1):
#             if n % i == 0:
#                 count += 1
#         if count == 2:
#             print(n)
# prime(1, 20) 


n = int(input())
a = str(n)
b = a[::-1]
print(int(b))