def first_class_demo(test_cases: list[dict]) -> list:
    # Implement apply_twice(f, x) and compose(f, g) inside
    # test_cases: list of {'op': 'apply_twice'|'compose', 'x': int, 'f': str, 'g': str}
    # f/g are lambda descriptions: 'double'=x*2, 'inc'=x+1, 'square'=x*x
    # Return list of results
    
    f_registry = {
        "double": lambda x:x*2,
        "inc": lambda x: x+1,
        "square": lambda x: x*x,    
    }
    ouptput = []
    
    for case in test_cases:
        if case["op"] == "apply_twice":
            ouptput.append(
                f_registry[case["f"]](f_registry[case["f"]](case["x"]))
            )
        elif case["op"] == "compose":
            ouptput.append(
                f_registry[case["f"]](f_registry[case["g"]](case["x"]))
            )
     
    return ouptput
