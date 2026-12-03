with open("day1/day1input.txt", "r") as f:
    lines = f.readlines()

value_counts = {}

for line in lines:
    line = line.strip()
    if value_counts.get(line):
        value_counts[line] += 1
    else: 
        value_counts[line] = 1

highest_value_counts = sorted(value_counts, key=value_counts.get, reverse=True)[:3]

highest_value_counts_product = int(highest_value_counts[0]) * int(highest_value_counts[1]) * int(highest_value_counts[2])
print(highest_value_counts_product)

lowest_value_counts = sorted(value_counts, key=value_counts.get)[:3]
lowest_value_counts_product = int(lowest_value_counts[0]) * int(lowest_value_counts[1]) * int(lowest_value_counts[2])
print(lowest_value_counts_product)