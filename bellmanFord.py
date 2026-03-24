def findOut(v: list, d: list, j: int) -> int:
  mi = 10000
  for i in range(len(v)):
    if d[v[i][0]][j-1] + v[i][1] < mi:
      mi = d[v[i][0]][j-1] + v[i][1]
  return mi

def editV(G: list) -> list:
  for i in range(len(G)):
    for j in range(len(G[i])):
      G[i][j][0] -= 1
  return G



G: list = [[[2, 4]], [[3, -2], [4, 3]], [[1, 1], [4, 3]], []]
G = editV(G)
s: int = 1
n: int = len(G)
d: list = [[10000 for i in range(n+1)] for j in range(n+1)]
d[s][0] = 0
for j in range(1,n+1):
  for v in range(n):
    d[v][j] = min(d[v][j-1], findOut(G[v],d,j))
print(d)