from random import randint
stop = ''

def is_valid_to_from(x):
    if x.isdigit() or (x.startswith('-') and x[1:].isdigit()):
        return True
    else:
        return False

def get_num_from():
    y = input()
    while not is_valid_to_from(y):
        print("Please, write number")
        y = input()
    return int(y)    

def get_num_to(num_from):
    y = input()
    while not is_valid_to_from(y) or int(y) < num_from:
        print("Please, write number")
        y = input()
    return int(y)

def is_valid(x, num_from, num_to):
    if (x.isdigit() or (x.startswith('-') and x[1:].isdigit())) and num_from <= int(x) <= num_to:
        return True
    else:
        return False

def get_number(num_from, num_to):
    y = input()
    while not is_valid(y, num_from, num_to):
        print("Please, write number")
        y = input()
    return int(y)

print('''       Welcome to number guessing game.''')

while True:
    count = 1
    print(f'''I'm thinking of a number between two numbers. Enter the starting number''')
    num_from = get_num_from()
    print("Enter the ending number")
    num_to = get_num_to(num_from)
    
    print('Enter your guess')
    num = randint(num_from, num_to)
    num_user = get_number(num_from, num_to)
    while num != num_user:
        if num > num_user:
            print("That's too low, try again")
            count += 1
            num_user = get_number(num_from, num_to)
        elif num < num_user:
            print("That's too high, try again")
            count += 1
            num_user = get_number(num_from, num_to)
    print(f'''Congratulations, you win in {count} attempts. Do you want to play again?''')
    print("Yes                                No")
    stop = input()
    if stop.lower() == 'yes':
        continue
    elif stop.lower() == 'no':
        break