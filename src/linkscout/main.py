from .checker import check_url
from .parser import extract_links
from .parser import normalize_url
from .crawler import check_page
import asyncio

async def main():
    print("Linkscout works!")
    await check_page("https://quotes.toscrape.com/")

if __name__== "__main__":
    asyncio.run(main())

