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
def average():
    a = int(input())
    b = int(input())
    c = int(input())
    d = (a + b + c) / 3
    return d

print(average())


