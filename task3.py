import networkx as nx
import matplotlib.pyplot as plt
import heapq
import math
G = nx.DiGraph()

G.add_node('A')
G.add_node('B')
G.add_node('C')
G.add_node('D')
G.add_node('E')
G.add_node('F')

G.add_edge('A', 'B', weight=3)
G.add_edge('A', 'C', weight=2)
G.add_edge('B', 'C', weight=1)
G.add_edge('B', 'E', weight=3)
G.add_edge('C', 'D', weight=8)
G.add_edge('E', 'F', weight=4)
G.add_edge('D', 'F', weight=2)
G.add_edge('B', 'D', weight=4)
G.add_edge('E', 'D', weight=4)

pos=nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, arrows=True)

labels=nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.show()

def dijkstra(G, start):
    distan={n:math.inf for n in G.nodes}
    prev={n:None for n in G.nodes}
    distan[start]=0

    heap=[(0,start)]

    while heap:
        d,u=heapq.heappop(heap)
        if d!=distan[u]:
            continue

        for v in G.successors(u):
            w=G[u][v].get("weight",1)
            nd=d+w
            if nd<distan[v]:
                distan[v]=nd
                prev[v]=u
                heapq.heappush(heap,(nd,v))

    return distan,prev

def path_maker(prev, start, target):
    path=[]
    cur=target
    while cur is not None:
        path.append(cur)
        if cur==start:
            break
        cur=prev[cur]
    path.reverse()
    return path if path and path[0]==start else None