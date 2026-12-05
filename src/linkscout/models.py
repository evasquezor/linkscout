from enum import Enum
from dataclasses import dataclass

class LinkStatus(Enum):
    OK = "ok"
    REDIRECT = "redirect"
    BROKEN = "broken"
    SERVER_ERROR = "server_error"
    TIMEOUT = "timeout"
    NETWORK_ERROR = "network_error"

@dataclass
class LinkResult:
    url: str
    status_code: int | None
    status: LinkStatus
    error: str | None
    source_url: str | None
