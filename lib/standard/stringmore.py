"""
Pypackage StringMore builtin
By Aali-NSMBVS-new (founder)
"""

# Alias to "a string"[::-1]
def reverse(string: str):
    return string[::-1]

# Reverse words
def words_reverse(string: str):
    result = string.split(" ")
    result = result[::-1]
    result = " ".join(result)
    return result
