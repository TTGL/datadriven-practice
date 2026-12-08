def the_solo_act(codes: list[int]):
    count_map = {}

    for code in codes:
        if code in count_map:
            count_map[code] += 1
        else:
            count_map[code] = 1
    
    exactly_once = [k for k, v in count_map.items() if v == 1]

    return [code for code in codes if code in exactly_once]
