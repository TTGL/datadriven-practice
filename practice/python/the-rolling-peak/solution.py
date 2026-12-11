def max_avg_subarray(nums, k):
    
    max_avg = None
    if len(nums) < k:
        return max_avg
    
    for increment in range(0, len(nums) - k + 1):
        subarr_avg = sum(nums[increment:increment + k]) / k
        if not max_avg or subarr_avg > max_avg:
            max_avg = subarr_avg

    return max_avg
