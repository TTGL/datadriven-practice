def most_frequent_review(store_reviews: dict[str, list[str]]) -> str:
    count_map = {}
    for store, reviews in store_reviews.items():
        for review in set(reviews):
            if review in count_map:
                count_map[review] += 1
            else:
                count_map[review] = 1
    
    widest = [store for store, count in count_map.items() if count == max(count_map.values())]
    if len(widest) != 1:
        widest.sort()
    
    return widest[0]
  
        
