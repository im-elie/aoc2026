# Parse
data = []
with open('input', 'r') as file:
	for line in file.readlines():
		data.append(int(line))

# Solve 1
d = dict()

for e in data:
	if e not in d:
		d[e] = 0
	d[e] += 1

sorted_keys = sorted(d.keys(), key = lambda x: d.get(x))

result1 = sorted_keys[-1] * sorted_keys[-2] * sorted_keys[-3]

print(result1)

# Solve 2
result2 = sorted_keys[0] * sorted_keys[1] * sorted_keys[2]

print(result2)
