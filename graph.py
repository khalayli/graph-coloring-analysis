class Vertex:
    
    def __init__(self, name):
        self.name = name
        # This is a dictionary of vertices; where the edges go from here.
        self.Edges = {}
    
    def new_edge(self, out_vertex):
        self.Edges[out_vertex.name] = out_vertex
    
    def remove_edge(self, out_vertex):
        self.Edges.pop(out_vertex.name)

class Graph:
    def __init__(self):
        self.Vertices = {}
    
    def new_vertex(self, name):
        # generates a distinct ID for the vertex
        if name not in self.Vertices:
            self.Vertices[name] = Vertex(name)
    
    def new_edge(self, name1, name2):
        if name1 not in self.Vertices or name2 not in self.Vertices:
            return
        
        if (name2 not in self.Vertices[name1].Edges and name1 not in self.Vertices[name2].Edges):
            self.Vertices[name1].new_edge(self.Vertices[name2])
            self.Vertices[name2].new_edge(self.Vertices[name1])
    
    def remove_edge(self, name1, name2):
        if name1 not in self.Vertices or name2 not in self.Vertices:
            return
        
        if (name2 in self.Vertices[name1].Edges):
            self.Vertices[name1].remove_edge(self.Vertices[name2])
        if (name1 in self.Vertices[name2].Edges):
            self.Vertices[name2].remove_edge(self.Vertices[name1])
    
    def get_small_graph(self, n_vertices):
        # Returns a graph with any n vertices and the edges between them.
        small_graph = Graph()
        
        counter = 0
        for vertex in self.Vertices:
            if counter >= n_vertices:
                break
            
            small_graph.new_vertex(vertex)
            for edge in self.Vertices[vertex].Edges:
                if edge in small_graph.Vertices:
                    small_graph.new_edge(vertex, edge)
            
            counter += 1
        
        return small_graph
    
    def __str__(self):
        toReturn = ""
        for v_name in self.Vertices:
            toReturn += v_name + ": "
            
            first = True
            for e_name in self.Vertices[v_name].Edges:
                if first: first = False
                else: toReturn += ", "
                
                toReturn += e_name
            toReturn += '\n'
            
        return toReturn