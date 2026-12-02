import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
from collections import deque
def listBFS(adj):
    n=len(adj)
    visited=[False]*n
    q=deque([0])
    visited[0]=True
    print("BFS using adjacency list :",end=" ")
    while q:
        u=q.popleft()
        print(u,end=" ")
        for v in adj[u]:
            if not visited[v]:
                visited[v]=True
                q.append(v)
    print()
def matrixBFS(matrix):
    n=len(matrix)
    visited=[False]*n
    q=deque([0])
    visited[0]=True
    print("BFS using adjacency matrix :",end=" ")
    while q:
        u=q.popleft()
        print(u,end=" ")
        for v in range(n):
            if matrix[u][v]==1 and not visited[v]:
                visited[v]=True
                q.append(v)
    print()
if __name__=="__main__":
    n=int(input("Enter no. of vertices : "))
    adj=[list(map(int,input(f"Enter neighbors of {i} : ").split())) for i in range(n)]
    matrix=np.zeros((n,n),dtype=int)
    for i in range(n):
        for j in adj[i]:
            matrix[i][j]=1
    print("Adjacency list :")
    for i in range(n):
        print(f"{i} : {adj[i]}")
    listBFS(adj)
    print("Adjacency matrix :")
    for row in matrix:
        print(row)
    matrixBFS(matrix)
    G=nx.Graph()
    for i in range(n):
        for j in adj[i]:
            G.add_edge(i,j)
    nx.draw(G,with_labels=True)
    plt.show()