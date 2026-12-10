def quantile_calculator(data: list[float], percentile: float):
    from math import floor, ceil
    # Step 1. Sort the input
    data_s = sorted(data)
    
    # Step 2. Searching for a position for a given percentile
    rank = 1 + ((len(data_s) - 1) * percentile/100)
    
    # Step 3. Linear interpolation - searching for a value between two closest
    # Define indices of neighbouring elements 
    rank_f, rank_c = floor(rank), ceil(rank)
    index_f, index_c = rank_f - 1, rank_c - 1
    fraction = rank - rank_f
    
    # Calculating the value
    # Floor + a fraction of diff between two values that is over floor rank
    value = data_s[index_f] + (fraction * (data_s[index_c] - data_s[index_f]))

    return value
