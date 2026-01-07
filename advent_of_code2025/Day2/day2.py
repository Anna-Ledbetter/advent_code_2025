# day 2, 2025
# Anna Ledbetter

sum = 0

with open('input-2.txt', 'r') as f:
    sets = f.read().strip().split(',')

for set in sets:
    ids = set.split('-')
    #print(f"ids: {ids}, ids[0]: {type(ids[0])}")
    start = int(ids[0])
    end = int(ids[1])
    for id in range(start, end+1, + 1):
        seq = str(id)
        size = len(seq)
        #print(f"seq: {seq[0:(size//2)] == seq[size//2:]}")
        if (size % 2) == 0:
            if seq[0:(size//2)] == seq[size//2:]:
                sum += id
                #print(f"{ids} has invalid ID, {id}.")

print(f"invalid IDs: {sum}")

