import httpx
import asyncio
import time
from .checker import check_url, fetch_html
from .parser import extract_links, normalize_url, is_valid_link

async def check_page(start_url: str) -> None:
    
    html = fetch_html(start_url)
    links = extract_links(html)
    urls = [normalize_url(start_url, link) for link in links if is_valid_link(link)]
    
    start = time.perf_counter()

    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(
            *(check_url(client, url) for url in urls)
        )

    end = time.perf_counter()

    for result in results:
        print(result)

    print(f"Links: {len(links)}")
    print(f"Gesamtdauer: {end - start:.2f}")

   

