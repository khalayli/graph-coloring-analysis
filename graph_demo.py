from graph import Graph
from graph_generator import KColorable_Graph_Generator

graph_gen = KColorable_Graph_Generator()
# method parameters are 'n', 'k', 'p=0.5'
graph = graph_gen.generate_online_kcolourable_graph(20, 2, 0.5)
print(graph)