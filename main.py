import sys
from stats import word_count, char_count, sort

def get_book_text(path):
    with open(path) as f:
        content = f.read()
    return content
   
def main():
    if len(sys.argv) != 2: #prevent hard-code path in get_book_text
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        
    books_content = get_book_text(sys.argv[1])
    
    wc = word_count(books_content)
    
    num_of_char = char_count(books_content)
    
    sorted_list = sort(num_of_char)

    print("============ BOOKBOT ============")
    print("----------- Word Count ----------")
    print(f"Found {wc} total words")
    print("--------- Character Count -------")
    for s in sorted_list:
        if s["char"].isalpha():
            print(f"{s["char"]}: {s["num"]}")
    print("============= END ===============")
    
main()