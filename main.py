import sys
from stats import get_num_words, get_character_count, character_report
def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()    
    
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_text = get_book_text(sys.argv[1])
    total_words = get_num_words(book_text)    
    ## previous assignment print(get_book_text("books/frankenstein.txt"))
    character_count = get_character_count(book_text)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print (f"Found {total_words} total words")
    print("--------- Character Count -------")
    report = character_report(character_count)
    for item in report:        
        if item['char'].isalpha():
            print (f"{item['char']}: {item['num']}")
    print("============= END ===============")
main()