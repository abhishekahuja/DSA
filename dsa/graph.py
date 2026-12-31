
class Graph:
    def __init__(self, edges):
        self.edges = edges
        self.graph_dict = {}
        for start, end in self.edges:
            if start in self.graph_dict:
                self.graph_dict[start].append(end)
            else:
                self.graph_dict[start] = [end]
        print("Graph dict:", self.graph_dict);

    def getPaths(self, start, end, path = []):
        path = path + [start]
        paths = []
        if start == end :
            return [path]
        if start not in self.graph_dict:
            return []
        for node in self.graph_dict[start]:
            if node not in path:
                new_paths = self.getPaths(node, end, path)
                for p in new_paths:
                    paths.append(p)
        return paths

    def shortest_path(self, start, end, path = []):
        path = path + [start]
        if start not in self.graph_dict:
            return None
        if start == end:
            return path
        shortest_path = None
        for node in self.graph_dict[start]:
            if node not in path:
                sp = self.shortest_path(node, end, path)
                if sp:
                    if shortest_path is None or len(sp) < len(shortest_path):
                        shortest_path = sp
        return shortest_path



routes = [
    ("Mumbai", "Paris"),
    ("Mumbai", "Dubai"),
    ("Paris", "Dubai"),
    ("Paris", "New York"),
    ("Dubai", "New York"),
    ("New York", "Toronto"),
]

r = Graph(routes)
print(r)
print(r.edges)
print(r.graph_dict)
print(r.getPaths("Mumbai", "New York"))
print(r.shortest_path("Mumbai", "New York"))

