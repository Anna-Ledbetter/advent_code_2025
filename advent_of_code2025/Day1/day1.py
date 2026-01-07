# day 1, 2025
# Anna Ledbetter

password = 0
dial = 50

with open('input.txt', 'r') as file:
    for line in file:
        direction = line[0]  # 'L' or 'R'
        number = int(line[1:].strip())  # Convert rest to integer
        if direction == 'L': 
            number *= -1 
        dial += number
        dial %= 100
        print(f"The dial is rotated {direction}{number} to point at {dial}")

        if dial == 0 : 
            password += 1

print(f"The password is {password}")  
