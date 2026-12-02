def find_fare_pair(fares, target):
    pairs = []
    for index_o in range(0, len(fares) - 1):
        for index_i in range(index_o + 1, len(fares)):
            if fares[index_o] + fares[index_i] == target:
                pairs.append([index_o, index_i])
    
    if len(pairs) == 0:
        return None
    
    return sorted(pairs, key = lambda x: x[1])[0]
