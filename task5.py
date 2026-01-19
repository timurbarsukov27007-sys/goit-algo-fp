import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    def __init__(self, key, color="#87CEEB"):  # skyblue
        self.left=None
        self.right=None
        self.val=key
        self.color=color
        self.id=str(uuid.uuid4())

def add_edges(graph,node,pos,x=0,y=0,layer=1):
    if node is not None:
        graph.add_node(node.id,color=node.color,label=node.val)
        if node.left:
            graph.add_edge(node.id,node.left.id)
            l=x-1/(2**layer)
            pos[node.left.id]=(l,y-1)
            add_edges(graph,node.left,pos,x=l,y=y-1,layer=layer+1)
        if node.right:
            graph.add_edge(node.id,node.right.id)
            r=x+1/(2**layer)
            pos[node.right.id]=(r,y-1)
            add_edges(graph,node.right,pos,x=r,y=y-1,layer=layer+1)
    return graph

def draw_tree_step(tree_root,title=""):
    tree=nx.DiGraph()
    pos={tree_root.id:(0,0)}
    add_edges(tree,tree_root,pos)

    colors=[n[1]["color"] for n in tree.nodes(data=True)]
    labels={n[0]:n[1]["label"] for n in tree.nodes(data=True)}

    plt.clf()
    plt.title(title)
    nx.draw(tree,pos=pos,labels=labels,arrows=False,node_size=2500,node_color=colors)
    plt.draw()


def hex_to_rgb(h):
    h=h.lstrip("#")
    return (int(h[0:2],16),int(h[2:4],16),int(h[4:6],16))

def rgb_to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(rgb[0],rgb[1],rgb[2])

def gradient_colors(n,start="#0B1F3A",end="#CFE9FF"):
    s=hex_to_rgb(start)
    e=hex_to_rgb(end)
    if n<=1:
        return [rgb_to_hex(s)]
    out=[]
    for i in range(n):
        t=i/(n-1)
        r=int(s[0]+(e[0]-s[0])*t)
        g=int(s[1]+(e[1]-s[1])*t)
        b=int(s[2]+(e[2]-s[2])*t)
        out.append(rgb_to_hex((r,g,b)))
    return out

def collect_nodes_bfs(root):
    nodes=[]
    q=deque()
    if root:
        q.append(root)
    while q:
        cur=q.popleft()
        nodes.append(cur)
        if cur.left:
            q.append(cur.left)
        if cur.right:
            q.append(cur.right)
    return nodes

def reset_colors(root,base="#87CEEB"):
    for n in collect_nodes_bfs(root):
        n.color=base

def visualize_dfs(root,delay=0.8):
    reset_colors(root)
    nodes=collect_nodes_bfs(root)
    colors=gradient_colors(len(nodes))
    color_i=0

    plt.ion()
    plt.figure(figsize=(10,6))

    stack=[]
    if root:
        stack.append(root)

    while stack:
        cur=stack.pop()

        cur.color=colors[color_i]
        color_i+=1

        draw_tree_step(root,title=f"DFS step {color_i}: visit {cur.val}")
        plt.pause(delay)

        if cur.right:
            stack.append(cur.right)
        if cur.left:
            stack.append(cur.left)

    plt.ioff()
    plt.show()

def visualize_bfs(root,delay=0.8):
    reset_colors(root)
    nodes=collect_nodes_bfs(root)
    colors=gradient_colors(len(nodes))
    color_i=0

    plt.ion()
    plt.figure(figsize=(10,6))

    q=deque()
    if root:
        q.append(root)

    while q:
        cur=q.popleft()
        cur.color=colors[color_i]
        color_i+=1
        draw_tree_step(root,title=f"BFS step {color_i}: visit {cur.val}")
        plt.pause(delay)
        if cur.left:
            q.append(cur.left)
        if cur.right:
            q.append(cur.right)

    plt.ioff()
    plt.show()

root=Node(0)
root.left=Node(4)
root.left.left=Node(5)
root.left.right=Node(10)
root.right=Node(1)
root.right.left=Node(3)

visualize_dfs(root,delay=0.8)
visualize_bfs(root,delay=0.8)
