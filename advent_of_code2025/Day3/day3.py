# day 3, 2025
# Anna Ledbetter

def find(temp_bank, jolts):
    pos = -1
    digit = 9
    while(pos == -1):
        pos = temp_bank.find(str(digit))
        #print(f"jolts{j}, digit{digit}, temp{b}, pos{pos}")
        digit -= 1
    jolts += temp_bank[pos]
    return jolts, pos

sum = 0
with open('input-3.txt', 'r') as file:
    for line in file: 
        bank = line[0:]
        j = ''
        b = bank[:(len(bank)-2)]
        j, p = find(b,j)
        b = bank[p+1:]
        j, p = find(b,j)
        print(f"j: {j}")
        sum += int(j)
        

print(f"sum: {sum}")

# python3 day3.py