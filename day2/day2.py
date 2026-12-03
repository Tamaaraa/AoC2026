# part 1

values = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

prev_number = 0
sum = 0

with open("day2/day2input.txt", "r") as f:
    input = f.readlines()

for character in input[0].strip():
    if values[character] < prev_number:
        sum += (6 - (prev_number - values[character]))
    elif values[character] == prev_number:
        sum += 6
    else:
        sum += values[character] - prev_number

    prev_number = values[character]

print(sum)

# part 2

character_counts = {'r': input[0].count('r'), 'o': input[0].count('o'), 'y': input[0].count('y'), 'g': input[0].count('g'), 'b': input[0].count('b'), 'v': input[0].count('v')}

sum2 = 0
best = 'r'
best_move = 0
prev_number = 'r'
for _ in range(len(input[0].strip())):
    for char, count in character_counts.items():
        if count > 0:
            if values[char] < values[prev_number]:
                move = 6 - (values[prev_number] - values[char])
            elif values[char] == values[prev_number]:
                move = 6
            else:
                move = values[char] - values[prev_number]

            if move > best_move:
                best_move = move
                best = char

    character_counts[best] -= 1
    sum2 += best_move
    prev_number = best
    best_move = 0

print(sum2)