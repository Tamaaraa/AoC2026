from collections import deque

with open("day5/day5input.txt" , "r") as f:
    input = f.readline().split(' ')

def solve1(input):
    number_set = {0}
    res = 0

    for i in range(len(input)):
        for j in range(len(input)):
            for k in range(len(input)):
                res = process_input(res, input[k])
                res = process_input(res, input[j])
                res = process_input(res, input[i])
                number_set.add(res)
                res = 0

    return sum(number_set)

def solve2(input):
    number_set = {0}
    queue = deque([0])

    while queue: 
        res = queue.popleft()
        for instr in input: 
            next_res = process_input(res, instr)
            if next_res in number_set or next_res > 9999:
                continue
            queue.append(next_res)
            number_set.add(next_res)

    return sum(number_set)

def process_input(res, instr):
    match instr:
        case "[bksp]":
            return res // 10
        case "[9]":
            return res * 10 + 9
        case "[oct]":
            return int(str(oct(res))[2:])
        case "[*6]":
            return res * 6
        case "[8]":
            return res * 10 + 8
        case "[/2]":
            return res // 2
        case "[*7]":
            return res * 7
        case "[1->9]":
            return int(str(res).replace('1', '9'))
        case "[0->5]":
            return int(str(res).replace('0', '5'))


print(solve1(input))
print(solve2(input))