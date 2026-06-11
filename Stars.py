n = int(input("Enter the number of rows: "))
# for i in range(1,5):
#     print( "*" * (2*i-1) )         # odd number of stars each line

# for i in range(1,n*2):
#     if i%2!=0:
#         # print(i*"*")                same above but in different way
#         print( "*" * (2*i-1) )         # odd number of stars each line

# for i in range(1,n+1):
#     print("*" * n)   # same number of rows ,columns 

# for i in range(1,n+1): 
#     print("*" * (n-i+1)) /same number of rows but decreasing number of columns

# for iin range(1,n+1):
#     print(" " * (n-i) + "*" * (2*i-1)) /same number of rows but increasing number of columns with spaces

# for i in range(1,n+1):
#     print()  / problem name: right angle triangle

# for i in range(1,n+1):
#     print (" "* i + "*" * n) // slide pattern with spaces

# for i in range(1,n+1):
#     print(" " * i , "*" * (n-i))  // reverse right angle triangle with spaces

# / diamond pattern

# for i in range(n):
#     print(" " * (n - i - 1) + "*" * (2 * i + 1))
# for i in range(n - 2, -1, -1):
#     print(" " * (n - i - 1) + "*" * (2 * i + 1))
# // instead of printing stars we can print numbers for the right angle triangle

for i in range(1, n + 1):
    for j in range(i):
        print(i, end="")
    print()