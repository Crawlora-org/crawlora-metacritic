import os

from crawlora_metacritic import MetacriticClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MetacriticClient(api_key=api_key) as client:
    browse = client.browse(type='game', per_page=5)
    print('browse', browse)
    game = client.game(slug='elden-ring')
    print('game', game)
