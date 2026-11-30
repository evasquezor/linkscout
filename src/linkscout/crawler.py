import httpx
from .checker import check_url, fetch_html
from .parser import extract_links, normalize_url, is_valid_link

def check_page(start_url: str) -> None:
    html = fetch_html(start_url)
    links = extract_links(html)

    for link in links:
        if is_valid_link(link):
            normalized_url = normalize_url(start_url, link)
            
            status_code = check_url(normalized_url)
            if status_code == 200:
                print(f"{normalized_url} - OK")
            else:
                print(f"{normalized_url} - {status_code}")

