# day 4, 2025
# Anna Ledbetter

with open('input-4.txt', 'r') as file:
    graph = [line.strip() for line in file]  

count = 0
for r in range(len(graph)):
    for c in range(len(graph[r])):
        if graph[r][c] == '@':
            spot_count = -1
            flag = 0 # change to false
            for x in range(-1, 2, +1):
                if flag:
                    break
                if r+x >= 0 and r+x < len(graph):
                    if flag: # prob delete
                        break
                    print("")
                    for y in range(-1, 2, +1):
                        if flag:
                            break
                        if c+y >= 0 and c+y < len(graph[r]):
                            print(graph[r+x][c+y], end='')
                            if graph[r+x][c+y] == '@':
                                spot_count += 1
                                if spot_count == 4: 
                                    flag = 1
            if flag == 0:
                count += 1
        print(f"\n{count}")

print(f"count is {count}")

# python3 day4.py