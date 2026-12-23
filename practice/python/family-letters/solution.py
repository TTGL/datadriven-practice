def anagram_groups(words: list) -> list:
    
    if len(words) == 1:
        return [words]
    
    # Sort alphabetically
    words_sorted = sorted(words)
    output = []
    processed = []
    
    for indx_o in range(0, len(words_sorted)):
        if indx_o in processed:
            continue
        
        processed.append(indx_o)
        temp = [words_sorted[indx_o]]
        for indx_i in range(indx_o + 1, len(words_sorted)):
            if set(words_sorted[indx_o]) == set(words_sorted[indx_i]):
                processed.append(indx_i)
                temp.append(words_sorted[indx_i])

        output.append(temp)

    return output
