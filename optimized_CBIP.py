# CBIP Algorithm
# Author: Sami Khalayli
# With contributions by Philippe Lizotte

# The algorithm runs in a worst case time of O(V*(V+E)) = O(V^2+VE)
# On sparse graphs it runs in O(V^2) and for dense graphs in O(V^3) .
# Its dominant operation is performing DFS on every revealed vertex which results in that time complexity.

from graph import Graph, Vertex
from collections import deque
import random

#BFS (Breadth-First Search) Helper
#Color mappings: 0-white 1-grey 2-black
#BFS here is altered to only visit revealed vertices and partition into A and B for k=2 graphs.
#Reference for DFS: CLRS 4th edition Chapter 20.3

def BFS(G, visitable, start_v):
    A = set()
    B = set()
    queue = deque([(start_v, 0)])
    A.add(start_v)
    
    visited = set([start_v])
    
    while queue:
        v, side = queue.popleft()
        
        for e in G.Vertices[v].Edges:
            if e not in visitable:
                continue
            if e not in visited:
                visited.add(e)
                if side == 0:
                    B.add(e)
                    queue.append((e, 1))
                else:
                    A.add(e)
                    queue.append((e, 0))

    return B

#Input G = (V,E) online graph
#Output: colors[] colored vertices
#Reference for CBIP: Pseudocode from the project description
def CBIP(G):
    colors = {}
    # 0 means there's no color
    # any integer higher than that represents a unique color
    #Initialize no colours
    for v_name in G.Vertices:
        colors[v_name] = 0

    #Randomize online order of vertices
    order = list(G.Vertices.keys())
    random.shuffle(order)
    
    visitable = set()

    for v in order:
        visitable.add(v)
        
        #Get connected components with only revealed vertices and partitioned into a and b
        #The DFS helper also partitions into A and B.
        B = BFS(G, visitable, v)

        #Set minimum color not in B
        usedColorsB = set()
        for vertex in B:
            if colors[vertex] != 0:
                usedColorsB.add(colors[vertex])
        potentialColor = 1
        
        while potentialColor in usedColorsB:
            potentialColor+= 1
        
        colors[v] = potentialColor

    return colors

# Example on a basic bipartite graph
if __name__ == "__main__":

    graph = Graph()

    graph.new_vertex('r')
    graph.new_vertex('g')
    graph.new_vertex('b')
    graph.new_vertex('o')
    graph.new_vertex('p')
    graph.new_vertex('y')

    graph.new_edge('r', 'b')
    graph.new_edge('p', 'g')
    graph.new_edge('g', 'r')
    graph.new_edge('r', 'o')
    graph.new_edge('b', 'p')
    graph.new_edge('g', 'y')

    print(graph)

    print(CBIP(graph))




