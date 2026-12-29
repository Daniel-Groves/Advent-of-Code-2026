with open("input.txt") as f:
    lines = [line.strip() for line in f]

lines = [line[line.index(":") + 2:] for line in lines]
seed, start, length = lines[0], int(lines[1]), int(lines[2])

str = seed
count = 0
while len(str) < start + length:
    if "abcde" in ((str[count:count + count + 1])[::-1]): print("AAA", len(str))
    str += (str[count:count + count + 1])[::-1]
    count += 1


print(str[start - 1:start + length - 1])
