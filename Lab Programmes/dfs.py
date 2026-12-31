
g={0:[1,2],1:[0,3],2:[0,3],3:[1,2]}
def dfs(s,v):
 if s not in v:
  print(s,end=" ");v.add(s)
  for x in g[s]:dfs(x,v)
dfs(0,set())
