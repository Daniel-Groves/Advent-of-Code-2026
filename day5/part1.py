with open("input.txt") as f:
    instrs = [i[1:-1] for i in f.readline().strip().split(" ")]
print(instrs)

def use_instr(instr, num):
    # looks like only single digit nums are used in instrs but 
    # I have tried to keep general for completions sake
    if instr == "bksp":
        if len(num) == 1:
            return "0"
        else:
            return num[:-1]
    elif instr == "oct":
        return oct(int(num))[2:]
    elif instr[0] == "*":
        return str(int(num) * int(instr[1:]))
    elif instr[0] == "/":
        return str(int(num) // int(instr[1:]))
    elif "->" in instr:
        l, r = instr.split("->")
        return num.replace(l, r)
    else:
        if num == "0": return instr
        return num + instr


reached = set()

for i in instrs:
    for j in instrs:
        for k in instrs:
            step1 = use_instr(i, "0")
            step2 = use_instr(j, step1)
            final = use_instr(k, step2)
            reached.add(step1)
            reached.add(step2)
            reached.add(final)

total = 0
for num in reached:
    total += int(num)

print(total)