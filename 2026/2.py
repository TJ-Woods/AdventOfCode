
with open("input_2.txt", "r") as file:
    prog = file.read()

map = ["r", "o", "y", "g", "b", "v"]

# Part 1

def traverse(prog, silent=True):
    total = 0
    for char in prog:
        if not silent: print(f"{char=}")
        steps = 1
        if char not in map: continue
        while (c := map[((total + steps) % len(map))]) != char:
            steps += 1
        else:
            total += steps
            if not silent: print(f"{steps=}")
            if not silent: print(f"{total=}")
    return total

print(traverse(prog))
print("Part 1 DONE")


# Part 2

def sort(prog, silent=True):
    sorted_prog = ["r"]

    for i in range(len(prog)-1):
        char = sorted_prog[-1]
        while True:
            if char in prog:
                sorted_prog.append(char)
                prog = prog.replace(char, "", count=1)
                break
            else:
                char = map[map.index(char) - 1]
    sorted_prog.pop(0)
    if not silent: print(sorted_prog)
    return sorted_prog

print(traverse(sort(prog)))
print("Part 2 DONE")
