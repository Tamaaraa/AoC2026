with open("day8/day8input.txt", "r") as f:
    input = f.readlines()

seed = input[0].split()[1]
password_start = int(input[1].split()[2])
password_length = int(input[2].split()[2])

def solve(seed, start, length):
    index = 0
    step = 1
    while len(seed) < start+length:
        for i in range (step):
            seed = seed + seed[index+step-i-1]
        index += 1
        step += 1

    return seed[start:start+length]


## part 2
p2_start = password_start + 100000000000000

index = 0
step = 0
while index < p2_start:
    step += 1
    index += step
    

offset = index+len(seed) - p2_start - password_length


print(solve(seed, password_start - 1, password_length))
print(solve(seed, step + offset, password_length)[::-1])