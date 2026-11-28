num=int(input("enter a decimal : "))

binary = ""
    
binary = ""
while num > 0:
        remainder = num % 2
        binary = str(remainder)+binary
        num = num // 2                    

print(binary)


