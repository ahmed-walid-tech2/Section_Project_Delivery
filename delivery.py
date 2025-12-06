import heapq

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    parent = {node: None for node in graph}
    pq = [(0, start)]

    while pq:
        current_cost, current_node = heapq.heappop(pq)

        if current_cost > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:
            new_cost = current_cost + weight

            if new_cost < distances[neighbor]:
                distances[neighbor] = new_cost
                parent[neighbor] = current_node
                heapq.heappush(pq, (new_cost, neighbor))

    return distances, parent


def build_path(parent, target):
    path = []
    current = target

    while current is not None:
        path.append(current)
        current = parent[current]

    return path[::-1]


if __name__ == "__main__":
    graph = {
        "A": [("B", 2), ("C", 4)],
        "B": [("E", 7)],
        "C": [("D", 3)],
        "D": [("E", 1)],
        "E": []
    }

    print("=== Delivery Route Optimizer ===")

    start = input("Enter starting point: ").upper()
    dest = input("Enter destination point: ").upper()

    if start not in graph or dest not in graph:
        print("Error: invalid node!")
        exit()

    distances, parent = dijkstra(graph, start)

    print(f"\nShortest time from {start} to {dest} = {distances[dest]} minutes")

    path = build_path(parent, dest)
    print("Best route ↓")
    print(" → ".join(path))
