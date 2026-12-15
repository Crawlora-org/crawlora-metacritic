# Crawlora Metacritic Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| metacritic | `metacritic.browse` | `metacritic-browse` | `GET /metacritic/browse` | `type` (query String enum{game, movie, tv} required)<br>`genre` (query String)<br>`sort` (query String enum{score, popularity, release_date, oldest})<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `MetacriticBrowseResponse` |  |
| metacritic | `metacritic.game` | `metacritic-game` | `GET /metacritic/game/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `MetacriticGameResponse` |  |
| metacritic | `metacritic.game_critic_reviews` | `metacritic-game-critic-reviews` | `GET /metacritic/game/{slug}/critic-reviews` | `slug` (path String required)<br>`page` (query i64)<br>`per_page` (query i64)<br>`sort` (query String enum{date, score, publication}) | `ApiKeyAuth` | `MetacriticGameCriticReviewsResponse` |  |
| metacritic | `metacritic.game_user_reviews` | `metacritic-game-user-reviews` | `GET /metacritic/game/{slug}/user-reviews` | `slug` (path String required)<br>`page` (query i64)<br>`per_page` (query i64)<br>`sort` (query String enum{date, score, helpful}) | `ApiKeyAuth` | `MetacriticGameUserReviewsResponse` |  |
| metacritic | `metacritic.movie` | `metacritic-movie` | `GET /metacritic/movie/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `MetacriticMovieResponse` |  |
| metacritic | `metacritic.movie_critic_reviews` | `metacritic-movie-critic-reviews` | `GET /metacritic/movie/{slug}/critic-reviews` | `slug` (path String required)<br>`page` (query i64)<br>`per_page` (query i64)<br>`sort` (query String enum{date, score, publication}) | `ApiKeyAuth` | `MetacriticMovieCriticReviewsResponse` |  |
| metacritic | `metacritic.movie_user_reviews` | `metacritic-movie-user-reviews` | `GET /metacritic/movie/{slug}/user-reviews` | `slug` (path String required)<br>`page` (query i64)<br>`per_page` (query i64)<br>`sort` (query String enum{date, score, helpful}) | `ApiKeyAuth` | `MetacriticMovieUserReviewsResponse` |  |
| metacritic | `metacritic.tv` | `metacritic-tv` | `GET /metacritic/tv/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `MetacriticTvResponse` |  |
| metacritic | `metacritic.tv_critic_reviews` | `metacritic-tv-critic-reviews` | `GET /metacritic/tv/{slug}/critic-reviews` | `slug` (path String required)<br>`page` (query i64)<br>`per_page` (query i64)<br>`sort` (query String enum{date, score, publication}) | `ApiKeyAuth` | `MetacriticTvCriticReviewsResponse` |  |
| metacritic | `metacritic.tv_user_reviews` | `metacritic-tv-user-reviews` | `GET /metacritic/tv/{slug}/user-reviews` | `slug` (path String required)<br>`page` (query i64)<br>`per_page` (query i64)<br>`sort` (query String enum{date, score, helpful}) | `ApiKeyAuth` | `MetacriticTvUserReviewsResponse` |  |
