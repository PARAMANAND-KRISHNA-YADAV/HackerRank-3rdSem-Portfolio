def dynamicArray(n, queries):
    seq = [[] for _ in range(n)]
    lastAnswer = 0
    result = []

    for query in queries:
        t, x, y = query
        idx = (x ^ lastAnswer) % n

        if t == 1:
            seq[idx].append(y)
        elif t == 2:
            lastAnswer = seq[idx][y % len(seq[idx])]
            result.append(lastAnswer)

    return result
