g: list[list] = []
n: int = len(g)
s: int = 1
d: list[int] = []
q: list[int] = []
for i in range(n):
  d.append(-1)
d[s] = 0
q.append(s)

while len(q) >= 1:
  u = q.pop(0)
  for v in g[u]:
    if d[v] == -1:
      d[v] = d[u] + 1
      q.append(v)
print(d[1:11])
