
def get_book_contents(path):
    
    with open(path) as f:
        book = f.read()
    
        return book
    
def get_word_count(book):
    
    return len(book.split())
    
def get_char_counts(book):

    char_counts = {}
    
    for char in book:
        char = char.lower()

        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1
    
    return char_counts

def sort_on(items):
    return items["num"]

def get_report(path):

    book = get_book_contents(path)

    word_count = get_word_count(book)
    char_counts = get_char_counts(book)

    sorted_counts = []

    for char in char_counts.keys():
        if char.isalpha():
            sorted_counts.append({
                "char": char,
                "num": char_counts[char]
            })

    sorted_counts.sort(key=sort_on, reverse=True)

    char_report = ""

    for dict in sorted_counts:
        char_report += f"{dict["char"]}: {dict["num"]}\n"

    return f"""============ BOOKBOT ============
Analyzing book found at {path}...
----------- Word Count ----------
Found {word_count} total words
--------- Character Count -------
{char_report}
============= END ==============="""