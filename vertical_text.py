# Create a function that converts a string into a 
# matrix of characters that can be read vertically. 
# Add spaces when characters are missing. 

# vertical_txt("Holy bananas")
# output = [
#   ["H", "b"],
#   ["o", "a"],
#   ["l", "n"],
#   ["y", "a"],
#   [" ", "n"],
#   [" ", "a"],
#   [" ", "s"]
# ]

def _get_longer_word(sentence):
    words = sentence.split(" ")
    longer_word = ""
    for word in words:
        if len(word) > len(longer_word):
            longer_word = word
    return len(longer_word)
    
def create_matrix(my_string):
    matrix = []
    words = my_string.split(" ")
    rows = _get_longer_word(my_string)
    cols = len(my_string.split(" "))

    for i in range(rows):
        row = []
        for word in words:
            if i >= len(word):
                row.append(" ")
            else:
                row.append(word[i])
        matrix.append(row)
    for row in matrix:
        print(row, end="\n")

create_matrix("Holy bananas")
create_matrix("Coding is amazing")