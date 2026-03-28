d = [0 for i in range(18)]
A = 2
B = 3
d[0] = 1
for i in range(1,18):
  if i - A>=0:
    d[i] += d[i-A]
  if i - B >= 0:
    d[i] += d[i-B]

print(d)
