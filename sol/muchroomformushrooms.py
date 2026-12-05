r,c=map(int, input().split())
if r == 1:
  print(c//3+(1 if c%3 else 0))
  exit()
if c == 1:
  print(1)
  exit()
if r == 2:
  print(c//2+1)
  exit()


print(-1)