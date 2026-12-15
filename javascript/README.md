# @crawlora-org/metacritic — Metacritic API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Metacritic API.
It exposes 10 API endpoints for game, movie, and TV browsing, title details, and critic and user reviews through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-javascript-homepage). It does not run a browser or scrape Metacritic locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Metacritic or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-javascript-pricing)

## Install

```sh
npm install @crawlora-org/metacritic
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { MetacriticClient } from "@crawlora-org/metacritic";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MetacriticClient({ apiKey });
const result1 = await client.browse({ type: "game", per_page: 5 });
console.log(result1);
const result2 = await client.game({ slug: "elden-ring" });
console.log(result2);
```

The client also exports `Client` as an alias for `MetacriticClient`. Operation
methods are available directly in camelCase and through the `metacritic`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-metacritic/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-metacritic/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Metacritic API endpoints

This package exposes each route below as a direct method and through the `metacritic` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-metacritic/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
