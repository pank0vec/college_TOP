def to_upper(text):
    return text.upper()

def return_chers(text):
    return len(text)

def is_palidrone(word):
    cleanned = word.replace(" ","").lower()
    return cleanned[::-1] == cleanned