# crawlora-metacritic — Metacritic API client for Python

Python client for Crawlora's hosted Metacritic API. It exposes 10 API endpoints covering game, movie, and TV browsing, title details, and critic and user reviews. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-python-homepage); the package does not run a browser or scrape
Metacritic locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Metacritic or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-python-pricing)

## Install

```sh
python -m pip install crawlora-metacritic
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_metacritic import MetacriticClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MetacriticClient(api_key=api_key) as client:
    result_1 = client.browse(type='game', per_page=5)
    print(result_1)
    result_2 = client.game(slug='elden-ring')
    print(result_2)
```

The package also exports `Client` as an alias for `MetacriticClient`. Operation
methods are available directly in snake_case and through the `metacritic`
group. The async package client is `AsyncMetacriticClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-metacritic/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-metacritic/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_metacritic import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.browse(type='game', per_page=5)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-metacritic/blob/main/examples/python.py) for a complete usage example.

## Supported Metacritic API endpoints

This package exposes every route below through direct snake_case methods and the `metacritic` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-metacritic/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/metacritic/browse` | `metacritic-browse` | Browse Metacritic titles |
| `GET` | `/metacritic/game/{slug}` | `metacritic-game` | Get a Metacritic game |
| `GET` | `/metacritic/game/{slug}/critic-reviews` | `metacritic-game-critic-reviews` | List a Metacritic game's critic reviews |
| `GET` | `/metacritic/game/{slug}/user-reviews` | `metacritic-game-user-reviews` | List a Metacritic game's user reviews |
| `GET` | `/metacritic/movie/{slug}` | `metacritic-movie` | Get a Metacritic movie |
| `GET` | `/metacritic/movie/{slug}/critic-reviews` | `metacritic-movie-critic-reviews` | List a Metacritic movie's critic reviews |
| `GET` | `/metacritic/movie/{slug}/user-reviews` | `metacritic-movie-user-reviews` | List a Metacritic movie's user reviews |
| `GET` | `/metacritic/tv/{slug}` | `metacritic-tv` | Get a Metacritic TV show |
| `GET` | `/metacritic/tv/{slug}/critic-reviews` | `metacritic-tv-critic-reviews` | List a Metacritic TV show's critic reviews |
| `GET` | `/metacritic/tv/{slug}/user-reviews` | `metacritic-tv-user-reviews` | List a Metacritic TV show's user reviews |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
