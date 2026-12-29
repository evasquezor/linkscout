import httpx
from .models import LinkResult, LinkStatus


async def check_url(client: httpx.AsyncClient, url: str) -> LinkResult:
    try:
        response = await client.get(
            url,
            timeout=10,
            follow_redirects=True
        )
        
        return LinkResult(
            url=url, 
            status_code=response.status_code,
            status=classify(response.status_code),
            error=None,
            source_url=None
        )
    except httpx.TimeoutException as e:
        return LinkResult(
            url=url, 
            status_code=None,
            status=LinkStatus.TIMEOUT,
            error=str(e),
            source_url=None
        )
    
    except httpx.RequestError as e:
         return LinkResult(
            url=url, 
            status_code=None,
            status=LinkStatus.NETWORK_ERROR,
            error=str(e),
            source_url=None
        )

def classify(status_code: int) -> LinkStatus:
    if str(status_code).startswith("2"):
        return LinkStatus.OK
    elif str(status_code).startswith("3"):
        return LinkStatus.REDIRECT
    elif str(status_code).startswith("4"):
        return LinkStatus.BROKEN
    elif str(status_code).startswith("5"):
        return LinkStatus.SERVER_ERROR

    raise ValueError(f"Unbekannter HTTP-Statuscode: {status_code}")
    


def fetch_html(url: str) -> str:
    response = httpx.get(
        url,
        timeout=10,
        follow_redirects=True
    )
    html = response.text
    return html