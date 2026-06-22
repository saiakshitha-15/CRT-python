# LIST 
list = list(map(int,input().split()))
# for i in range(0,len(list)):
#     if list[i]%2==0:
#         print("even",end="")
#     else:
#         print("odd")

# odd position 
# for i in range(0,len(list)):
#     if list[i]%2!=0:
#         print(list[i])

# product 
# product = 1
# for i in range(0,len(list)):
#     product = product*list[i]
# print(product)

# sort without .sort()
# list.sort()
# print(list)
# list = [3,1,2]
# pos = 0
# min = list[pos]
# for i in range(0,len(list)):
#     if min>list[1]:
#         min,list[1] = list[1],min
#     if min>list[2]:
#         min,list[2] = list[2],min
# list[pos] = min    
# print(list)

# data = [3, 1, 2]
# pos = 0
# min_index = pos 
# for i in range(pos + 1, len(data)):
#     if data[i] < data[min_index]:
#         min_index = i
# data[pos], data[min_index] = data[min_index], data[pos]
# print(data) 

# data = [3, 1, 2]

# for pos in range(len(data)):
#     # Assume the current position is the smallest
#     min_index = pos

#     # Inner loop: search the rest of the list for a smaller number
#     for i in range(pos + 1, len(data)):
#         if data[i] < data[min_index]:
#             min_index = i
            
#     # Swap the found minimum with the element at the current 'pos'
#     data[pos], data[min_index] = data[min_index], data[pos]

# print(data) # Output: [1, 2, 3]


for i in range(len(list)):
    for j in range(i+1,len(list)):
        if list[i]>list[j]:
            temp = list[i]
            list[i] = list[j]
            list[j] = temp
print(list)  

