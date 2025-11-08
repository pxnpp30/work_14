class Vertex:
    def __init__(self, end):
        self.end = end
        self.next = None
        
class Edge:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        
class Graph:
    def __init__(self, V):
        self.V = V
        self.point = [None] * V

def create_graph(edges, x, V):
    graph = Graph(V)
    for i in range(V):
        graph.point[i] = None
        
    for i in range(x):
        start = edges[i].start
        end = edges[i].end
        v = Vertex(end)
        v.next = graph.point[start]
        graph.point[start] = v 
        
    return graph



V = int(input("Enter number V(Vertex): "))

E = int(input("Enter number edges(Edges): "))

edges = []
for i in range(E):
    print(f"\nEdge ที่ {i+1}:")
    start = int(input("  Start (start): "))
    end = int(input("  End (end): "))
    edges.append(Edge(start, end))

graph = create_graph(edges, len(edges), V)

print("\nGraph created is:")
for i in range(V):
    ptr = graph.point[i]
    while ptr is not None:
        print("({} -> {})".format(i, ptr.end), end="\t")
        ptr = ptr.next
    print()
