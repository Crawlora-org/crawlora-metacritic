"""Typed Metacritic client for the Crawlora hosted API."""

from .platform import MetacriticClient, AsyncMetacriticClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = MetacriticClient
AsyncClient = AsyncMetacriticClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Metacritic'
PLATFORM = 'metacritic'
CONTRACT_REVISION = 'sha256:69fe8cca5623dcf220dbf278fc38439e2655ec41194c4b03e812df09c0313d32'

__all__ = [
    "MetacriticClient", "AsyncMetacriticClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
