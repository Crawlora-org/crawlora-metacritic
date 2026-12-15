# Metacritic API endpoint reference and client usage

This reference lists all 10 public Metacritic API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/metacritic`, `crawlora-metacritic`, and `crawlora-metacritic` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Metacritic locally; Crawlora is independent from and not endorsed by Metacritic or its owners.

The package tracks the public API contract revision `sha256:69fe8cca5623dcf220dbf278fc38439e2655ec41194c4b03e812df09c0313d32` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `metacritic`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `browse` | `browse` | `metacritic.browse` | `GET /metacritic/browse` | `type` (query, required; values: `game`, `movie`, `tv`), `genre` (query, optional), `sort` (query, optional; values: `score`, `popularity`, `release_date`, `oldest`), `page` (query, optional), `per_page` (query, optional) | Browse Metacritic titles |
| `game` | `game` | `metacritic.game` | `GET /metacritic/game/{slug}` | `slug` (path, required) | Get a Metacritic game |
| `gameCriticReviews` | `game_critic_reviews` | `metacritic.game_critic_reviews` | `GET /metacritic/game/{slug}/critic-reviews` | `slug` (path, required), `page` (query, optional), `per_page` (query, optional), `sort` (query, optional; values: `date`, `score`, `publication`) | List a Metacritic game's critic reviews |
| `gameUserReviews` | `game_user_reviews` | `metacritic.game_user_reviews` | `GET /metacritic/game/{slug}/user-reviews` | `slug` (path, required), `page` (query, optional), `per_page` (query, optional), `sort` (query, optional; values: `date`, `score`, `helpful`) | List a Metacritic game's user reviews |
| `movie` | `movie` | `metacritic.movie` | `GET /metacritic/movie/{slug}` | `slug` (path, required) | Get a Metacritic movie |
| `movieCriticReviews` | `movie_critic_reviews` | `metacritic.movie_critic_reviews` | `GET /metacritic/movie/{slug}/critic-reviews` | `slug` (path, required), `page` (query, optional), `per_page` (query, optional), `sort` (query, optional; values: `date`, `score`, `publication`) | List a Metacritic movie's critic reviews |
| `movieUserReviews` | `movie_user_reviews` | `metacritic.movie_user_reviews` | `GET /metacritic/movie/{slug}/user-reviews` | `slug` (path, required), `page` (query, optional), `per_page` (query, optional), `sort` (query, optional; values: `date`, `score`, `helpful`) | List a Metacritic movie's user reviews |
| `tv` | `tv` | `metacritic.tv` | `GET /metacritic/tv/{slug}` | `slug` (path, required) | Get a Metacritic TV show |
| `tvCriticReviews` | `tv_critic_reviews` | `metacritic.tv_critic_reviews` | `GET /metacritic/tv/{slug}/critic-reviews` | `slug` (path, required), `page` (query, optional), `per_page` (query, optional), `sort` (query, optional; values: `date`, `score`, `publication`) | List a Metacritic TV show's critic reviews |
| `tvUserReviews` | `tv_user_reviews` | `metacritic.tv_user_reviews` | `GET /metacritic/tv/{slug}/user-reviews` | `slug` (path, required), `page` (query, optional), `per_page` (query, optional), `sort` (query, optional; values: `date`, `score`, `helpful`) | List a Metacritic TV show's user reviews |

## Client forms

- JavaScript: import `MetacriticClient` (also exported as `Client`) from `@crawlora-org/metacritic`; use `new MetacriticClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `MetacriticClient` (also exported as `Client`) from `crawlora_metacritic`; use `with MetacriticClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncMetacriticClient`, used with `async with` and `await`.
- Rust: add `crawlora-metacritic` with Cargo; import `Client` and the generated operation parameter struct, then call `client.metacritic.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-metacritic/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
