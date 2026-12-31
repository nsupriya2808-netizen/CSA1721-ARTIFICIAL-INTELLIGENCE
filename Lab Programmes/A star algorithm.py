
import heapq
g={0:{1:1,2:4},1:{3:2},2:{3:1},3:{}}
h={0:3,1:2,2:1,3:0}
def astar(s,t):
 q=[(h[s],0,s)]
 while q:
  f,c,u=heapq.heappop(q)
  if u==t:return c
  for x,w in g[u].items():
   heapq.heappush(q,(c+w+h[x],c+w,x))
print("Cost:",astar(0,3))
