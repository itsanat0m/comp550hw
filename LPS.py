def findMax(A: list) -> int:
  i: int = 0
  n: int = len(A)
  j: int = n
  m: int = 0
  if(i == j-1)| (j == 0):
    return m
  if A[i] == A[j-1]:
    m = 2 + findMax(A[i+1:j-1])
  else:
    m = max(findMax(A[:j-1]), findMax(A[i+1:]))
  return m

a: str = "accabbbcaacbcabcaccaabcbabaabbaaabaacbbaccaacccbcc"
A:list = list(a)
m:int = findMax(A)

if (m%2 == 0):
  m +=1

print(m)