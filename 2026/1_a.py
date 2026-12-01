from collections import defaultdict

with open("input_1.txt", "r") as file:
    ids = file.readlines()

def prod(iter):
    total = 0
    for i in range(len(iter)):
        if i == 0:
            total = int(iter[i])
            continue
        total *= int(iter[i])
    return total

num_freq = defaultdict(int)
for id in ids:
    id = id.rstrip()
    num_freq[id] += 1


most = (sorted_frq := sorted(num_freq, key=num_freq.get, reverse=True))[:3]
least = sorted_frq[-3:]

print("Most Common:")
print(prod(most))

print("Least Common:")
print(prod(least))

