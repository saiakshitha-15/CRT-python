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

# 2
# for i in range(1, n + 1):
#     for j in range(i):
#         print(i, end="")
#     print() // printing numbers in right angle triangle pattern

# num = 1
# for i in range(1, n + 1):
#     for j in range(i):
#         print(num, end=" ")
#         num += 1
#     print() 

# num = 1

# for i in range(1, n + 1):
#     start = num + i - 1
#     for j in range(i):
#         print(start - j, end=" ")
#     num += i
#     print()

# num = n * (n + 1) // 2

# for i in range(1, n + 1):
#     start = num - i + 1
#     for j in range(i):
#         print(start + j, end=" ")
#     print()
#     num -= i

# # 1
# for i in range(n, 0, -1):
#     for j in range(i):
#         print(i, end=" ")
#     print()

# 3
# for i in range(1, n + 1):
#     print("  " * (n - i), end="")
#     for j in range(i):
#         print(i, end=" ")
#     print()

# 4
# num = 1
# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end=" ")  
#     for j in range(i):
#         print(num, end=" ")
#         num += 1
#     print()

# 5
# num = 1
# for i in range(1, n + 1):
#     print("  " * (n - i), end="")
#     start = num + i - 1
#     for j in range(i):
#         print(start - j, end=" ")
#     num += i
#     print()

# 6
# num = n * (n + 1) // 2  # 10
# for i in range(1, n + 1):
#     # Print leading spaces
#     print("  " * (n - i), end="")
#     start = num - i + 1
#     for j in range(i):
#         print(start + j, end=" ")
#     print()
#     num -= i
     
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ", end=" ")
#     for j in range(i):
#         print(i,end=" ")
#     print()

# for i in range(1, n + 1):
#     print("  " * (n - i), end="")
#     for j in range(i):
#         print((i * (i + 1) // 2) - j, end=" ")
        
#     print()
# num = 1
# for i in range(1, n + 1):
#     print("  " * (n - i), end="")
#     start = num + i - 1
#     for j in range(i):
#         print(start - j, end=" ")
#     num += i
#     print()


# num = 10 
# for i in range(1,n + 1):
#     print(" " * (n - i), end="")
#     a = num
#     for j in range(i):
#       print(a, end=" ")
#       a = a+1
#     num = num - (i+1)

# num = 10
# for i in range(1, n + 1):
#     print("  " * (n - i), end="")
#     a = num
#     for j in range(i):
#         print(a, end=" ")
#         a = a + 1
#     num = num - (i + 1)
    
    # print()
for i in range(10,50):
    if(i%2==0):
        print(i)
