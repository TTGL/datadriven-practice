def count_key_occurrences(records, key):
    output = {}
    
    for record in records:
        if not key in record:
            continue
        
        if record[key] in output:
            output[record[key]] += 1
        else:
            output[record[key]] = 1

    return output
