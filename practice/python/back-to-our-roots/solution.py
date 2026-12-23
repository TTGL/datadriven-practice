def prefix_based_word_replacement(roots: list[str], sentence: str):
    words = [word for word in sentence.split(" ")]
    output = str()
    for index, word in enumerate(words):
        for root in sorted(roots, key = lambda x: len(x)):
            if word.startswith(root):
                words[index] = root
                break

    return " ".join(words)
