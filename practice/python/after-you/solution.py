def resolve_order(tasks: dict[str, list[str]]) -> list[str]:

    """
    Step 1. We need to have an adjecency list
    tasks has structure close to desired one, but the direction must be changed
    We need to have a bond like "task -> list of downstream tasks" to produce
    a corretly directed output
    
    Step 2. Here we're starting to implement Kahn's algorythm
    We need to calculate "in-degree" - amount of input vertices
    for each node
    
    This can be done with one loop across the input tasks
    """
    
    adj_list = {task: [] for task in tasks}
    in_degree = {task: 0 for task in tasks}
    for task, prereqs in tasks.items():
        # tasks holds exactly what we need - upstream tasks that must finish
        # before task will be picked up. We need a number of then
        in_degree[task] = len(prereqs)
        for prereq in prereqs:
            # "task -> list of downstream tasks" form to preperly
            # represent input as a directed graph
            adj_list[prereq].append(task)
    
    """
    Step 3. We create a queue
    """
    # deque here is "double-sided queue", meaning elements can be inserted
    # both from leftmosf and rightmost positions with the same complexity behind
    from collections import deque
    
    queue = deque(
        # We need to get all the elements with in_degree == 0
        # They have no prerequisites and will be executed first
        [node for node in in_degree if in_degree[node] == 0]
    )
    
    """
    Step 4. We're iterating based on the queue, taking one node and
    decreasing in_degree for all neighbouring nodes
    """
    output = []
    while queue:
        node = queue.popleft()
        output.append(node)
        next_wave = []
        
        for neighbour in adj_list[node]:
            in_degree[neighbour] -= 1
            
            if in_degree[neighbour] == 0:
                next_wave.append(neighbour)
        
        if next_wave:
            # Sort as the keys in the input
            next_wave = [node for node in tasks if node in next_wave]
            queue.extend(next_wave)
    
    if len(output) != len(in_degree):
        raise ValueError("Graph contains a cycle")

    return output
    
