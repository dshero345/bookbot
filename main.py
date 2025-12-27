def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents
def count_words(file_contents):
    word_count = 0
    words = file_contents.split()
    for word in words:
        word_count += 1
    return word_count

    
def main():
    total_words = count_words(get_book_text("books/frankenstein.txt"))    
    ## previous assignment print(get_book_text("books/frankenstein.txt"))
    print (f"Found {total_words} total words")

main()