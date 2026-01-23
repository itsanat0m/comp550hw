def explore(g: list[list], u: int, pre: list[int], post: list[int], t: int, back: int) -> tuple:
  pre[u] = t
  t+=1
  for v in g[u]:
    if pre[v] == -1:
      pre, post, t, back = explore(g, v, pre, post, t, back)
    else:
      back +=1  
  post[u] = t
  t += 1
  return pre, post, t, back


g: list[list] = [[], [19, 20, 24], [3, 9, 37], [2, 9, 14], [30], [4, 16, 21, 29, 33], [9, 13, 19, 24, 29, 39], [18, 20, 32, 39], [1, 2, 11, 17, 18, 19, 23, 33, 37], [3, 26, 29, 34, 36, 38], [1, 3, 15], [12, 13, 31, 32], [7, 11, 13, 20, 21, 28, 29], [14, 27, 29], [15, 20, 33], [3, 27], [15, 20, 29, 31], [18, 37, 38], [5, 10, 20, 36, 40], [18, 21, 29], [17, 23, 28], [8, 12, 14, 15, 16, 18, 19, 25, 30, 34, 40], [24, 27, 31, 35], [17, 25, 33, 36], [1, 2, 4, 5, 25, 35, 39], [4, 10, 14, 15, 34, 39], [4, 7, 14, 16, 17, 32], [14, 39], [19, 26], [1, 27], [7, 8, 17, 32, 33], [4, 9, 22, 28, 30, 38], [10, 23, 25, 30, 36, 37], [2, 3, 9, 23, 26, 31], [], [6, 27, 37], [1, 15, 18, 31, 32, 39], [7, 10, 15, 19, 22, 27, 29, 31], [5, 11, 27, 33], [2, 8, 20, 24, 40], [9, 11, 14, 16, 36]]
pre: list[int] = []
post: list[int] = []
t: int = 1
back: int = 0

for i in range(len(g)):
  pre.append(-1)
  post.append(-1)

for u in range(1,len(g)):
  if pre[u] == -1:
    pre, post, t, back = explore(g, u, pre, post, t, back)


print("pre: ")
print(pre[1:11])
print("post: ")
print(post[1:11])
print(back)



