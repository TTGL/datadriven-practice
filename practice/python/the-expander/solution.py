def rle_decode(encoded):
    letters = [l for l in encoded if l.isalpha()]
    multiplier = str()
    output = str()
    
    for index in range(0, len(encoded)):
        if encoded[index].isnumeric():
            multiplier += encoded[index]
        elif encoded[index].isalpha():
            output += int(multiplier) * encoded[index]
            multiplier = str()

    return output
