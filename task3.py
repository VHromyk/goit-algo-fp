import heapq


def dijkstra(graph, start):
    """Повертає словник {вершина: найкоротша відстань від start}."""
    distances = {v: float("inf") for v in graph}
    distances[start] = 0
    # Купа: (відстань, вершина)
    heap = [(0, start)]

    while heap:
        current_dist, current = heapq.heappop(heap)

        # Ігноруємо застарілі записи в купі
        if current_dist > distances[current]:
            continue

        for neighbor, weight in graph[current].items():
            new_dist = current_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))

    return distances


def run_task3():
    print("=== Завдання 3: Алгоритм Дейкстри ===\n")

    graph = {
        "A": {"B": 4, "C": 2},
        "B": {"A": 4, "C": 1, "D": 5},
        "C": {"A": 2, "B": 1, "D": 8, "E": 10},
        "D": {"B": 5, "C": 8, "E": 2, "F": 6},
        "E": {"C": 10, "D": 2, "F": 3},
        "F": {"D": 6, "E": 3},
    }

    start = "A"
    distances = dijkstra(graph, start)

    print(f"Граф: A-B:4, A-C:2, B-C:1, B-D:5, C-D:8, C-E:10, D-E:2, D-F:6, E-F:3")
    print(f"\nНайкоротші шляхи від вершини '{start}':")
    for vertex, dist in sorted(distances.items()):
        print(f"  {start} -> {vertex}: {dist}")
