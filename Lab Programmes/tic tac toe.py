
b=[' ']*9
w=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
for i in range(9):
 p='X' if i%2==0 else 'O'
 n=int(input(p+" position (1-9): "))-1
 if n not in range(9) or b[n]!=' ':
  print("Invalid position");break
 b[n]=p
 if any(b[a]==b[c]==b[d]==p for a,c,d in w):
  print(p,"Wins!");break
else:print("Draw!")
for i in range(0,9,3):print(b[i:i+3])
