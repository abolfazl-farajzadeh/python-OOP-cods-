with open("text.txt", "r") as f:
    text = f.read()
    print(text)
    print(len(text))
    lines = text.splitlines()
    print('lines', len(lines))
    words = text.split()
    print('words', len(words))