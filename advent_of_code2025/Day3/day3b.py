# day 3, 2025
# Anna Ledbetter

sum = 0
with open('input-3.txt', 'r') as file:
    for line in file: 
        bank = line[0:]
        jolts = ''
        p = 0
        for i in range(11,-1, -1):
            pos = -1
            digit = 9
            temp_bank = bank[p:(len(bank)-1-i)] 
            while(pos == -1):
                pos = temp_bank.find(str(digit))
                digit -= 1
            jolts += temp_bank[pos]
            p += (pos + 1)
        sum += int(jolts)
        
print(f"total_sum: {sum}")
