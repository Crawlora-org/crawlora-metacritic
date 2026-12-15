# Crawlora Metacritic API client for Java

The official Java client for Crawlora's hosted Metacritic API. It exposes 10 endpoints covering game, movie, and TV browsing, title details, and critic and user reviews. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-metacritic</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-java-console) to get an API key.

```java
import net.crawlora.metacritic.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.browse(Map.ofEntries(Map.entry("type", "game"), Map.entry("per_page", 5)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Metacritic API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-metacritic/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-metacritic)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-java-api-docs)
