# Metacritic clients for Crawlora

Official Crawlora client packages for the hosted Metacritic API. Access 10 API endpoints covering game, movie, and TV browsing, title details, and critic and user reviews from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Metacritic locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Metacritic or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/metacritic`](javascript/README.md)
- Python: [`crawlora-metacritic`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-metacritic`](go.mod)
- Ruby: [`crawlora-metacritic`](ruby/README.md)
- Java: [`net.crawlora:crawlora-metacritic:0.1.0`](java/README.md)
- PHP: [`crawlora/metacritic`](php/README.md)
- Rust: [`crawlora-metacritic`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 10 selected public Metacritic API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
