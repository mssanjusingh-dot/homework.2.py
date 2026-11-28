num = int(input("Enter a number : "))
reversed_num = 0



temp=num

while num > 0:
  last_digit = num % 10
  reversed_num = (reversed_num * 10) + last_digit
  num = num // 10




print("reverse of ",temp,"=",reversed_num)