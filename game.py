import random

#generate a random 4-digit number
secret_num = random.randrange(1000,10000)

attempts = 0

print("Welcome to the Mastermind! ")
print("Try to guess the 4-digit number.\n")

while True:

    try:
        guess=int(input("Guess the 4-digit number: "))

        if guess <1000 or guess > 9999:
            print("Please enter a valid 4-digit number.\n")
            continue
    except ValueError:
        print("Please enter numericc digits only.\n")
        continue

    attempts+=1

    #correct guess
    if guess == secret_num:
        print("\n You've become a Masterrmind!")
        print(f"It toook you only {attempts} tries")

    #convert nos to string for digit comparisons
    guess_str=str(guess)
    secret_num=str(secret_num)

    count= 0
    correct =['X'] * 4

    #check each digit
    for i  in range(4):
        if guess_str[i] == secret_num[i]:
            count+=1
            correct[i] = guess_str[i]

    print(f"\nNot quite the number. You did get {count} digit(s) correct.")

    if count > 0:
        print("Correctly placed digits:")
        print(" ".join(correct))

    print()