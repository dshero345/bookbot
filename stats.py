def get_num_words(file_contents):
    return len(file_contents.split())

def get_character_count(file_contents):
    all_lower_case = file_contents.lower()
    character_count = {}
    for char in all_lower_case:
        character_count[char] = character_count.get(char, 0) + 1
    return character_count

def sort_on(items):
    return items["num"]

def character_report(character_count):
    report_list = [
        {"char": char, "num": num}
        for char, num in character_count.items()
    ]
    report_list.sort(reverse=True, key=sort_on)
    return report_list