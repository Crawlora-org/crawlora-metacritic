# Crawlora Metacritic JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| metacritic | `metacritic.browse` | `metacritic-browse` | `GET /metacritic/browse` | `type` (query "game" \| "movie" \| "tv" required)<br>`genre` (query string)<br>`sort` (query "score" \| "popularity" \| "release_date" \| "oldest")<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `MetacriticBrowseResponse` |  |
| metacritic | `metacritic.game` | `metacritic-game` | `GET /metacritic/game/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `MetacriticGameResponse` |  |
| metacritic | `metacritic.gameCriticReviews` | `metacritic-game-critic-reviews` | `GET /metacritic/game/{slug}/critic-reviews` | `slug` (path string required)<br>`page` (query number)<br>`per_page` (query number)<br>`sort` (query "date" \| "score" \| "publication") | `ApiKeyAuth` | `MetacriticGameCriticReviewsResponse` |  |
| metacritic | `metacritic.gameUserReviews` | `metacritic-game-user-reviews` | `GET /metacritic/game/{slug}/user-reviews` | `slug` (path string required)<br>`page` (query number)<br>`per_page` (query number)<br>`sort` (query "date" \| "score" \| "helpful") | `ApiKeyAuth` | `MetacriticGameUserReviewsResponse` |  |
| metacritic | `metacritic.movie` | `metacritic-movie` | `GET /metacritic/movie/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `MetacriticMovieResponse` |  |
| metacritic | `metacritic.movieCriticReviews` | `metacritic-movie-critic-reviews` | `GET /metacritic/movie/{slug}/critic-reviews` | `slug` (path string required)<br>`page` (query number)<br>`per_page` (query number)<br>`sort` (query "date" \| "score" \| "publication") | `ApiKeyAuth` | `MetacriticMovieCriticReviewsResponse` |  |
| metacritic | `metacritic.movieUserReviews` | `metacritic-movie-user-reviews` | `GET /metacritic/movie/{slug}/user-reviews` | `slug` (path string required)<br>`page` (query number)<br>`per_page` (query number)<br>`sort` (query "date" \| "score" \| "helpful") | `ApiKeyAuth` | `MetacriticMovieUserReviewsResponse` |  |
| metacritic | `metacritic.tv` | `metacritic-tv` | `GET /metacritic/tv/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `MetacriticTvResponse` |  |
| metacritic | `metacritic.tvCriticReviews` | `metacritic-tv-critic-reviews` | `GET /metacritic/tv/{slug}/critic-reviews` | `slug` (path string required)<br>`page` (query number)<br>`per_page` (query number)<br>`sort` (query "date" \| "score" \| "publication") | `ApiKeyAuth` | `MetacriticTvCriticReviewsResponse` |  |
| metacritic | `metacritic.tvUserReviews` | `metacritic-tv-user-reviews` | `GET /metacritic/tv/{slug}/user-reviews` | `slug` (path string required)<br>`page` (query number)<br>`per_page` (query number)<br>`sort` (query "date" \| "score" \| "helpful") | `ApiKeyAuth` | `MetacriticTvUserReviewsResponse` |  |
