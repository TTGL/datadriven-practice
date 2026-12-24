from collections import defaultdict


def top_destination(shipments):
    dest_map = defaultdict(list)

    for _, destinations in shipments.items():
        seen = set()
        for destination in destinations:
            if len(dest_map[destination]) < 1:
                dest_map[destination] = [-1, -1]
                seen.add(destination)
                continue
            else:
                dest_map[destination][0] -= 1
                if destination not in seen:
                    seen.add(destination)
                    dest_map[destination][1] -= 1

    dest_sorted = sorted(dest_map.items(), key=lambda item: (item[1], item[0]))
    
    if len(dest_map.values()) == 0:
        return None
    
    return dest_sorted[0][0]
