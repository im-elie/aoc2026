# Parse
data = ""
with open('input', 'r') as file:
	data = file.readline()[:-1]

# Solve 1
l = "roygbv"
v = dict()
for i in range(len(l)):
	v[l[i]] = i
m = 6

result1 = 0
s = 'r'
for e in data:
	result1 += 1 + ((v.get(e) - v.get(s) - 1) % m)
	s = e

print(result1)

# Solve 2
c = []
for k in v.keys():
	c.append(data.count(k))

result2 = 0
s = 'r'
for i in range(m):
	j = (i * (m - 1)) % m
	if c[j]:
		result2 += 1 + ((j - v.get(s) - 1) % m)
		s = l[j]
		result2 += m * (c[j] - 1)

print(result2)
