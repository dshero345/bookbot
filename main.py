from stats import get_num_words,get_character_count,character_report
def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents
    
def main():
    total_words = get_num_words(get_book_text("books/frankenstein.txt"))    
    ## previous assignment print(get_book_text("books/frankenstein.txt"))
    character_count = get_character_count(get_book_text("books/frankenstein.txt"))
    print(f"============ BOOKBOT ============/nAnalyzing book found at books/frankenstein.txt.../n----------- Word Count ----------")
    print (f"Found {total_words} total words")
    #print (character_count)
    print("--------- Character Count -------")
    report = character_report(character_count)
    for item in report:        
        print (f"{item['char']}: {item['num']}")
    print("============= END ===============")
main()