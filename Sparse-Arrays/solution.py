def matchingStrings(stringList, queries):
    freq = {}

    for s in stringList:
        if s in freq:
            freq[s] += 1
        else:
            freq[s] = 1

    result = []

    for q in queries:
        result.append(freq.get(q, 0))

    return result
