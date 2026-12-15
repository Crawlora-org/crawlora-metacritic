"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class MetacriticClient(CrawloraClient):
    """Synchronous Metacritic API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-metacritic-python/0.1.0')
        super().__init__(*args, **kwargs)

    def browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('metacritic-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('metacritic-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def game_critic_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('metacritic-game-critic-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def game_user_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('metacritic-game-user-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def movie(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('metacritic-movie', params, response_type=response_type, timeout=timeout, headers=headers)

    def movie_critic_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('metacritic-movie-critic-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def movie_user_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('metacritic-movie-user-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def tv(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('metacritic-tv', params, response_type=response_type, timeout=timeout, headers=headers)

    def tv_critic_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('metacritic-tv-critic-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def tv_user_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('metacritic-tv-user-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncMetacriticClient(AsyncCrawloraClient):
    """Asynchronous Metacritic API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-metacritic-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('metacritic-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('metacritic-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game_critic_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('metacritic-game-critic-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game_user_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('metacritic-game-user-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def movie(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('metacritic-movie', params, response_type=response_type, timeout=timeout, headers=headers)

    async def movie_critic_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('metacritic-movie-critic-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def movie_user_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('metacritic-movie-user-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tv(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('metacritic-tv', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tv_critic_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('metacritic-tv-critic-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tv_user_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('metacritic-tv-user-reviews', params, response_type=response_type, timeout=timeout, headers=headers)
