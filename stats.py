def get_num_words(file_contents):
    word_count = 0
    words = file_contents.split()
    for word in words:
        word_count += 1
    return word_count

def get_character_count(file_contents):
    all_lower_case = file_contents.lower()
    character_count = {}

    for char in all_lower_case:
        if char in character_count:
            character_count[char] += 1
        else:
            character_count[char] = 1
    return character_count

def sort_on(items):
    return items["num"]

def character_report(character_count):
    report_list=[]
    for char, num in character_count.items():
        char_dict = {"char": char, "num": num}
        if char_dict["char"].isalpha():
            report_list.append(char_dict)
    report_list.sort(reverse=True, key=sort_on)
    return report_list




       
