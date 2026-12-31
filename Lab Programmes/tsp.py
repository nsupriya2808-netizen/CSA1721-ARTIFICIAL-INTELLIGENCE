
from itertools import permutations

g=[[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]]

p=permutations(range(1,4))
r=min((sum(g[a][b] for a,b in zip((0,)+x,x+(0,))),x) for x in p)

print("Minimum cost:",r[0])
print("Path:",(0,)+r[1]+(0,))
