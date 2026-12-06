def detect_anomalies(data: list[tuple[float, float]], window: int, threshold: float) -> list[dict]:
    
    """
    We need to process only elements that have a full window
    behind
    """
    import math
    output = []
    
    # Not enough preceding elements, skipping
    if len(data) <= window:
        return output
    
    # Starting from the first index that have window elements behind
    for idx in range(window, len(data)):
        rolling_mean = sum([x[1] for x in data[idx - window:idx]]) / window
        rolling_variance = sum([pow(x[1] - rolling_mean, 2) for x in data[idx - window:idx]]) / window
        
        if rolling_variance == 0:
            continue
        
        rolling_std = math.sqrt(rolling_variance)
        z_score = (data[idx][1] - rolling_mean) / rolling_std
        
        if abs(z_score) > threshold:
            output.append(
                {
                    "value": data[idx][1],
                    "z_score": z_score,
                    "timestamp": data[idx][0],
                    "rolling_std": rolling_std,
                    "rolling_mean": rolling_mean,
                }
            )

    return output
