def main():
    path = "task2.csv"

    edges = []
    vertices = set()

    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            u_str, v_str = line.split(',')
            u, v = int(u_str), int(v_str)
            edges.append((u, v))
            vertices.add(u)
            vertices.add(v)

    if not vertices:
        print(())
        return

    n = max(vertices)
    adj = [[0] * n for _ in range(n)]

    for u, v in edges:
        adj[u - 1][v - 1] = 1
        adj[v - 1][u - 1] = 1

    result = tuple(tuple(row) for row in adj)

    print(result)


if __name__ == "__main__":
    main()
