with open("input.txt") as f:
    instrs = [i[1:-1] for i in f.readline().strip().split(" ")]
print(instrs)

def use_instr(instr, num):
    # looks like only single digit nums are used in instrs but 
    # I have tried to keep general for completions sake
    new_num = ""

    if instr == "bksp":
        if len(num) == 1:
            new_num = "0"
        else:
            new_num = num[:-1]
    elif instr == "oct":
        new_num = oct(int(num))[2:]
    elif instr[0] == "*":
        new_num = str(int(num) * int(instr[1:]))
    elif instr[0] == "/":
        new_num = str(int(num) // int(instr[1:]))
    elif "->" in instr:
        l, r = instr.split("->")
        new_num = num.replace(l, r)
    else:
        if num == "0": new_num = instr
        else: new_num = num + instr

    if len(new_num) > 4: 
        return num
    else: return new_num

stack = {"0"}
reached = set()

while stack:
    num = stack.pop()
    for instr in instrs:
        result = use_instr(instr, num)
        if result in reached: continue
        else:
            reached.add(result)
            stack.add(result)

total = 0
for num in reached:
    total += int(num)
print(total)


