#imports

import stats #local stats module
import sys


def get_book_text(file_path):
    with open(file_path, 'r') as file:
        return file.read()

def main():

    #get the book to read as arguments
    if(len(sys.argv) < 2):
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    path_to_book_file = sys.argv[1]


    #Read the book contents
    book_text = get_book_text(path_to_book_file)

    #Get the word count
    stats.get_number_of_words_in_text(book_text)
    
    #Get character counts
    char_counts = stats.get_character_count(book_text)
    

    #Sort the character counts
    sorted_counts = stats.sort_character_counts(char_counts)

    #Print the sorted character counts
    for char, count in sorted_counts:
        if char.isalpha():
            print(f"{char}: {count}")

main()
