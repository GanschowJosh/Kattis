n=int(input())
mp={
  'S':6,
  'M':8,
  'L':12
}
amt={
  'S':0,
  'M':0,
  'L':0
}

for _ in range(n):
  s,l=input().split()
  l=int(l)
  amt[s]+=l

# print(amt)
tot=0
for sz,a in amt.items():
  tot+=a//mp[sz]
  # print(tot,sz,a)
  if a%mp[sz]:
    tot += 1
print(tot)