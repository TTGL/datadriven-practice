def kth_missing(ids, k):
    #K has not runned past
    gaps = [gap for gap in range(min(ids), max(ids) + 1) if gap not in ids]
    
    if k > len(gaps):
        return max(ids) + (k - len(gaps))
    else:
        return gaps[k - 1]
