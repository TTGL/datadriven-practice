def prefix_sum(nums):
    output = []
    if not nums:
        return output
    
    for num in nums:
        if not output:
            output.append(num)
            continue
        
        output.append(num+output[-1])

    return output
