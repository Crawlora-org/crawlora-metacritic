# Crawlora Metacritic API client for Ruby (`crawlora-metacritic`)

This Ruby gem calls Crawlora's hosted Metacritic API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering game, movie, and TV browsing, title details, and critic and user reviews; it does not call or scrape Metacritic directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-ruby-pricing)

## Install

```ruby
gem "crawlora-metacritic"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/metacritic"

client = Crawlora::Metacritic::Client.new
result = client.request("metacritic-browse", JSON.parse("{\"type\": \"game\", \"per_page\": 5}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Metacritic::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Metacritic API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-metacritic/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-metacritic) for account setup, the API operation reference, and release history.
