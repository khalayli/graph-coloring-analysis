import random

from graph_generator import KColorable_Graph_Generator
from graph import Graph, Vertex

# This algorithm runs in O(E) time...
# ...since it effectively runs through each edge twice...
# ...and the nested while loop must run the same or less iterations...
# ...than the nested for loop (which runs in O(E) time.

def FirstFit(G):
    colors = {}
    # 0 means there's no color
    # any integer higher than that represents a unique color
    for v_name in G.Vertices:
        colors[v_name] = 0
    order = list(G.Vertices.keys())
    random.shuffle(order)
    
    used_colors = set()
    for current_vertex in order:
        # Use a boolean set to see which colors have been taken.
        used_colors.clear()
        for edge in G.Vertices[current_vertex].Edges:
            current_color = colors[edge]
            if current_color != 0:
                used_colors.add(current_color)
        
        # Keep checking integers until one is found that isn't in the set.
        color_candidate = 1
        while color_candidate in used_colors:
            color_candidate += 1
        
        colors[current_vertex] = color_candidate
        # print(colors)
    # print(colors)
    return colors

if __name__ == '__main__':
    KGG = KColorable_Graph_Generator()
    FirstFit(KGG.generate_online_kcolourable_graph(10,2,0.9))