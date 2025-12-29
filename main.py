from stats import get_num_words,get_character_count
def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents
    
def main():
    total_words = get_num_words(get_book_text("books/frankenstein.txt"))    
    ## previous assignment print(get_book_text("books/frankenstein.txt"))
    character_count = get_character_count(get_book_text("books/frankenstein.txt"))
    print (f"Found {total_words} total words")
    print (character_count)
main()