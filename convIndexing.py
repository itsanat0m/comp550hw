def oneToZeroAdjList(d: list) -> list:
  for vert in d:
    if len(vert) != 0:
      for edge in vert:
        edge[0] -= 1
  return d

