
g={'A':['B','C'],'B':['A','C'],'C':['A','B']}
colors=['Red','Green','Blue']
c={}
def solve(v):
 if v==len(g):return True
 n=list(g)[v]
 for x in colors:
  if all(c.get(i)!=x for i in g[n]):
   c[n]=x
   if solve(v+1):return True
   del c[n]
 return False
solve(0)
print(c)
