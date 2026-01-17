from stats import get_num_words, get_num_letters, sorted_list, get_path


def get_book_text(input_path):
    with open(input_path) as p:
	    return p.read()
 
def main():
    print(f"============ BOOKBOT ============ \nAnalyzing book found at {get_path()}...")
    print("----------- Word Count ---------- \nFound " + get_num_words(get_book_text(get_path())) + " total words")
    print("--------- Character Count -------") 
    sort_list = sorted_list(get_num_letters(get_book_text(get_path())))
    for line in sort_list:
        print(f"{line['char']}: {line['num']}")
    print("============= END ===============")
    

main()