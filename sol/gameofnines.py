# for i in range(10):
#   for j in range(1,10):
#     st=set()
#     curr=i+j
#     while curr not in st:
#       st.add(curr)
#       curr+=j
#       curr%=10
#     if 9 in st:
#       print(i,j)

n=int(input())
amt=[0]*10
for _ in range(n):
  i=int(input())
  amt[i]+=1

if any(amt[i] for i in [1,3,7]):
  print(1)
  exit()

if amt[5] and any(amt[i] for i in [2,4,6,8]):
  print(1)
  exit()

print(n)
