def longest_unique_substr(s):
    output = 0
    
    for left in range(0, len(s) - 1):
        for right in range(left + 1, len(s) + 1):
            slice_s = s[left: right]
            subset_s = set(slice_s)
            
            if len(slice_s) == len(subset_s) and len(slice_s) > output:
                output = len(slice_s)

    return output
