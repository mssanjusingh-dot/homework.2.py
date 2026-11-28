num=3
print("Guess the number between 1 to 50")

count=0
attempts=5

while count < attempts : 
    user_input=int(input("guess the number\n u only have 5 attempts to guess it"))
 
    count += 1 
    if user_input == 3 :
        print("ur guess is right")
    elif user_input < num :
        print("ur guess is ")
    elif user_input > num :
        print("ur guess is  hot")
    elif user_input > 10 :
        print("ur guess is ice cold")
    elif user_input >2 and user_input < 5 :
        print("ur guess is very hot")

    print("remaining attempts : ", attempts-count)

if user_input != 17 : 
    print("wrong guess the number is 17")
