def flat_map_one_level(items: list) -> list[int]:
    output = []
    for item in items:
        if isinstance(item, list):
            output += item
        else:
            output.append(item)

    return output
