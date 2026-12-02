from collections import Counter
from math import prod

with open("input.txt") as f:
    input = [int(line.strip()) for line in f]

top_three = list(map(lambda x: x[0], Counter(input).most_common()[-3:]))
print(prod(top_three))
