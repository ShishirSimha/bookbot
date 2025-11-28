from collections import Counter

def get_number_of_words_in_text(text):
    words = text.split() #using default split
    print(f"Found {len(words)} total words")

def get_character_count(text):
    text_to_count = text.lower().strip()
    char_count = Counter(text_to_count)
    return dict(char_count)


#Method to sort the list from greatest to least by the count.
def sort_character_counts(char_counts):
    sorted_counts = sorted(char_counts.items(), key=lambda x: x[1], reverse=True)
    return sorted_counts
