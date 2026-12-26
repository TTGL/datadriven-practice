def final_position(program):
    commands = [
        command.replace(" ","").lower()
        for command in program.split("\n")
        if command.strip() != ""
    ]
    start = 0
    
    for command in commands:

        if command.startswith("up"):
            start += int(command.replace("up",""))
        elif command.startswith("down"):
            start -= int(command.replace("down",""))
        else:
            raise ValueError("Unsupported command")
    
    return start
