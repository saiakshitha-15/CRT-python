# b = 2
# if 6 % b == 0:
#     print("Factor of 6")
# else:
#     print("b is not a factor of 6")

# a = float(input('enter a number:'))
# if a*100 %100 > 75:
#     print('pass')
# else:
#     print('fail')

# x,y = input('enter two numbers:').split()
# print(x,y)  uded to take two inputs in one line and split them into x and y

# a = int(input('enter a number:'))
# if a >160 :
#     print('Dangerously')
# elif a > 120:
#     print('Warning')
# elif a > 100:
#     print('High')
# elif a > 80:
#     print('Normal')
# else:
#     print('Low')

# a = int(input('enter the word:'))
# if a % 4 == 0 and a % 100 != 0 or a % 400 == 0:
#    print('leap year')
# else:
#     print('not a leap year')

# b = int(input('enter a number:'))
# if b%3 == 0 and 6 % b == 0:
#     print('Factor of 6 and divisible by 3')
# else:
#     print('Not a factor of 6 and not divisible by 3')

# c= 7.05
# if isinstance(c, int):
#     print('Integer')
# else:
#     # print('Not an integer') this is with keyword if we want to do without keyword we can do like this by dividing it by 1
#     if c/1 == c:
# c = 9
# num = 3
# if num*num == c:
#     print('Perfect square')
# a = input('enter a number:')
# l = len(str(a))//2
# print(str(a)[l])
# a = input('enter name:')
# print(a[-1] + a[1:-1] + a[0]) 
# s = int(input('enter a number:'))
# print(s*s)
# import cmath
# l = int(input('enter length:'))
# b = int(input('enter breadth:'))
# h = int(input('enter height:'))
# print("perimeter:", 2*(l+b))
# r = int(input('enter radius:'))
# print("area:", 1/3*3.14*r*r)
# x = int(input('enter b:'))
# z = int(input('enter c:'))
# y = int(input('enter a:'))
# print("roots:", (-x + cmath.sqrt(x**2 - 4*y*z)) / (2*y))
# u = input('enter the word:')
# print(u[::-1])

n = input("Enter a number: ")

if n == n[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
a= 4
b=5
c=6
if a>b and a>c:
    print("a is the largest")
elif b>a and b>c:
    print("b is the largest")
else:
    print("c is the largest")