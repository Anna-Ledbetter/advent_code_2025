# day 2, 2025
# Anna Ledbetter

sum = 0

with open('input-2.txt', 'r') as f:
    sets = f.read().split(',')

for set in sets:
    ids = set.split('-')
    start = int(ids[0])
    end = int(ids[1])
    for id in range(start, end+1, + 1):
        seq = str(id)
        pattern = ''
        for i in range(len(seq)//2 + 1):
            if (len(pattern) * seq.count(pattern)) == len(seq):
                sum += id
                break
            else:
                pattern += seq[i]

print(f"invalid IDs: {sum}")
