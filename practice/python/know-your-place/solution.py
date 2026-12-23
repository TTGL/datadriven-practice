def sort_by_value(d: dict) -> list:
    l = [[k,v] for k,v in d.items()]
    l.sort(key = lambda x: (-x[1], x[0]))

    return l
