def nth_highest_level(readings, n):
    readings_dedup = sorted(set(readings), reverse = True)
    output = None
    
    if len(readings_dedup) >= n:
        output = readings_dedup[n-1]
    
    return output
