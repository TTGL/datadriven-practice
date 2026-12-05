def sort_by_value(d: dict) -> list:
    l = [[k,v] for k,v in d.items()]
    output = sorted(l, key = lambda x: (-x[1], x[0]))

    return output
