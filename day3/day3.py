with open("day3/day3input.txt", "r") as f:
    input = f.readlines()

x_offset, y_offset = 1, 1
max_x = len(input[0].strip())
max_y = len(input)

squares_p1 = 0

while x_offset < max_x and y_offset < max_y:
    for x in range(0, max_x):
        for y in range(0, max_y):
            if input[y][x] == "#":
                if x + x_offset < max_x and y + y_offset < max_y:
                    if input[y][x+x_offset] == "#" and input[y+y_offset][x] == "#" and input[y+y_offset][x+x_offset] == "#":
                        squares_p1 += 1
            
    x_offset += 1
    y_offset += 1

print(squares_p1)

squares_p2 = 0

x_pos = 0
y_pos = 0

for y in range(0, max_y):
    for x in range(0, max_x):
        if input[y][x] == "#":
            for j in range(y, max_y):
                for i in range(x+1, max_x):
                    if input[j][i] == "#":
                        dx = i - x
                        dy = j - y
                        
                        x_pos = i - dy
                        y_pos = j + dx
                        if 0 <= x_pos < max_x and 0 <= y_pos < max_y:
                            if input[y_pos][x_pos] == "#":
                                x_pos -= dx
                                y_pos -= dy
                                if 0 <= x_pos < max_x and 0 <= y_pos < max_y:
                                    if input[y_pos][x_pos] == "#":
                                        squares_p2 += 1
                    x_pos = x
                    y_pos = y
        x_pos = 0
        y_pos = 0
print(squares_p2)