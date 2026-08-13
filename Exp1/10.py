import networkx as x
import matplotlib.pyplot as p
n=int(input("Vertices: "))
g=x.Graph()
g.add_nodes_from(range(n))
for i in range(n):
    for j in map(int,input(f"{i}: ").split()): g.add_edge(i,j)
x.draw(g,with_labels=1)
p.show()