with open("day4/day4input.txt", "r") as f:
    input = f.readlines()
    # merge together
    p2input = [''.join(line.strip() for line in input)]


def solve(barcodes):
    sum = 0
    for sequence in barcodes:
        for length in range(1, len(sequence) + 1):
            pattern = list(sequence[:length])

            valid = True

            for i in range(len(sequence)):
                pattern_index = i % length

                if sequence[i] != '?' and pattern[pattern_index] != '?':
                    if sequence[i] != pattern[pattern_index]:
                        valid = False
                        break

                elif sequence[i] != '?':
                    pattern[pattern_index] = sequence[i]

            if valid:
                sum += len(pattern)
                break

    return sum

print(solve(input))
print(solve(p2input))