def find_palindromes(tokens):
    output = []
    for token in tokens:
        token_to_alnum = [x.lower() for x in token if x.isalnum()]
        if token_to_alnum and token_to_alnum == token_to_alnum[::-1]:
           output.append(token) 
            
    return output
