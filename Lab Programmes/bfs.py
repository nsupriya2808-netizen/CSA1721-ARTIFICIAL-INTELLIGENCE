
from collections import deque

g={0:[1,2],1:[0,3],2:[0,3],3:[1,2]}

def bfs(s):
    q=deque([s])
    v={s}
    while q:
        u=q.popleft()
        print(u,end=" ")
        for x in g[u]:
            if x not in v:
                v.add(x)
                q.append(x)

bfs(0)

