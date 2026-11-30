from .checker import check_url
from .parser import extract_links
from .parser import normalize_url
from .crawler import check_page

def main():
    print("Linkscout works!")
    check_page("https://www.site-example.com/")

if __name__== "__main__":
    main()