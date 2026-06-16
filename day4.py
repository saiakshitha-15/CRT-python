# n = int(input())
# decimal to binary 
'''binary = ""
while n>0:
    rem = n%2
    binary =str(rem)+binary
    n = n//2
print(binary)"""

 Method-2

"""rem = 0
binary=''
while n !=0:
rem = n%2
n = n//2
binary = str(rem)
print(binary[::-1])
'''

# binary to decimal
'''decimal = 0
power =0
while n>0:
    num = n%10
    decimal = decimal+num*(2**power)
    power = power+1
    n = n//10
print(decimal)'''

# decimal to octal
'''octal = ""
while n>0:
    rem = n%8
    octal = str(rem)+octal
    n = n//8
print(octal)'''

# octal to decimal
''''decimal = 0
power = 0
while n >0:
    num = n%10
    decimal = decimal + num*(8**power)
    power = power+1
    n=n//10
if(num>=8):
        print("invalid")
else:
        print(decimal)'''

# decimal to hexa
'''hexa = ""
while n>0:
    rem=n%16
    if rem<10:
        hexa = str(rem) + hexa
    else:
        hexa= chr(rem+55)+hexa
    n = n//16
print(hexa)'''

# hexa to decimal
'''decimal = 0
power = 0
for i in range(len(n)-1, -1, -1):
    ch = n[i]
    if '0' <= ch <= '9':
        value = int(ch)
    else:
        value = ord(ch.upper()) - 55)
    decimal = decimal + value * (16 ** power)
    power += 1
print(decimal)'''

# binary to octal
'''octal = 0
place = 1
while n > 0:
    rem = n%1000
    decimal = 0   
    power = 1
    for i in range(3):
        digit = rem%10
        decimal = decimal+digit*power
        power = power *2
        rem = rem//10

    octal = decimal*place+octal
    place=place*10
    n = n//1000
print(octal)'''

# Method2
'''decimal = 0
power =0
while n>0:
    num = n%10
    decimal = decimal+num*(2**power)
    power = power+1
    n = n//10
octal = 0
place = 1
while decimal>0:
    rem = decimal%8
    octal = rem*place +octal
    place =place*10
    decimal= decimal//8
print(octal)'''

#  Method - 3
"""binary = input()
decimal = int(binary,2)
octal = ""
while decimal >0:
    octal = str(decimal%8)+octal
    decimal = decimal//8
print(octal)"""

# octal to binary 
'''octal = input()
decimal = int(octal,8)
binary = ''
while decimal>0:
   binary = str(decimal%2)+binary
   decimal = decimal//2
print(binary)'''



# binary to hexa
"""binary = input()
decimal = int(binary,2)
hexa="" 
while decimal>0:
    rem=decimal%16
    if rem<10:
        hexa = str(rem) + hexa
    else:
        hexa= chr(rem+55)+hexa
    decimal = decimal//16
print(hexa)"""


# hexa to binary
'''hexa = input()
decimal=int(hexa,16)
binary=""
while decimal>0:
   binary = str(decimal%2)+binary
   decimal = decimal//2
print(binary)'''

# octa to hexa
"""octal = input()
decimal=int(octal,8)
hexa = ""
while decimal>0:
    rem = decimal%16
    if rem < 10:
        hexa = str(rem) + hexa
    else:
        hexa = chr(rem+55)+hexa
    decimal = decimal//16
print(hexa)"""


# hexa to octa 
"""hexa = input()
decimal = int(hexa,16)
octal=""
while decimal>0:
      octal = str(decimal%8)+octal
      decimal = decimal//8
print(octal)   """

n = input()
reverse = n[::-1]
l = len(reverse)
pair = l // 3
left = l - (3 * pair)
if left != 0:
    nb = 3 - left
    reverse = reverse + ("0" * nb)
    pair = pair + 1
output = ""
start = 0
end = 3
for i in range(pair):
    pair2 = reverse[start:end]
    pow = 0
    s = 0
    while pow <= 2:
        r = int(pair2[pow]) * (2 ** pow)
        s = s + r
        pow = pow + 1
    output = output + str(s)
    start = end
    end = end + 3
print(output[::-1])