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

a = {"ABCDE", "AEIOUK", "RSTU"}
result = set()
for x in a:
    s = ""
    for ch in x:
        if ch not in "AEIOU":
            s = s + ch
    result.add(s)
print(result)