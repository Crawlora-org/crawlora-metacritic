from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelMetacriticUserReviewsResponseDoc = TypedDict('ModelMetacriticUserReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMetacriticUserReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMetacriticUserReviewsResponse = TypedDict('ModelMetacriticUserReviewsResponse', {
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'reviews': NotRequired[list[ModelMetacriticUserReview]],
    'slug': NotRequired[str],
    'sort': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMetacriticUserReview = TypedDict('ModelMetacriticUserReview', {
    'author': NotRequired[str],
    'date': NotRequired[str],
    'id': NotRequired[str],
    'platform': NotRequired[str],
    'quote': NotRequired[str],
    'score': NotRequired[int],
    'spoiler': NotRequired[bool],
    'thumbs_down': NotRequired[int],
    'thumbs_up': NotRequired[int],
}, total=False)

ModelMetacriticCriticReviewsResponseDoc = TypedDict('ModelMetacriticCriticReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMetacriticCriticReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMetacriticCriticReviewsResponse = TypedDict('ModelMetacriticCriticReviewsResponse', {
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'reviews': NotRequired[list[ModelMetacriticCriticReview]],
    'slug': NotRequired[str],
    'sort': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMetacriticCriticReview = TypedDict('ModelMetacriticCriticReview', {
    'author': NotRequired[str],
    'date': NotRequired[str],
    'platform': NotRequired[str],
    'publication': NotRequired[str],
    'publication_slug': NotRequired[str],
    'quote': NotRequired[str],
    'score': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelMetacriticProductResponseDoc = TypedDict('ModelMetacriticProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMetacriticProduct],
    'msg': NotRequired[str],
}, total=False)

ModelMetacriticProduct = TypedDict('ModelMetacriticProduct', {
    'countries': NotRequired[list[str]],
    'description': NotRequired[str],
    'duration': NotRequired[int],
    'genres': NotRequired[list[ModelMetacriticGenre]],
    'id': NotRequired[int],
    'image': NotRequired[str],
    'imdb_id': NotRequired[str],
    'imdb_url': NotRequired[str],
    'in_theaters': NotRequired[bool],
    'metascore': NotRequired[ModelMetacriticScoreSummary],
    'networks': NotRequired[list[str]],
    'platforms': NotRequired[list[ModelMetacriticPlatform]],
    'premiere_year': NotRequired[int],
    'production': NotRequired[ModelMetacriticProduction],
    'rating': NotRequired[str],
    'release_date': NotRequired[str],
    'season_count': NotRequired[int],
    'slug': NotRequired[str],
    'tagline': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'user_score': NotRequired[ModelMetacriticScoreSummary],
    'video': NotRequired[ModelMetacriticVideo],
}, total=False)

ModelMetacriticVideo = TypedDict('ModelMetacriticVideo', {
    'duration': NotRequired[int],
    'embed_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMetacriticScoreSummary = TypedDict('ModelMetacriticScoreSummary', {
    'max': NotRequired[int],
    'negative_count': NotRequired[int],
    'neutral_count': NotRequired[int],
    'positive_count': NotRequired[int],
    'review_count': NotRequired[int],
    'score': NotRequired[float],
    'sentiment': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMetacriticProduction = TypedDict('ModelMetacriticProduction', {
    'companies': NotRequired[list[str]],
    'crew': NotRequired[list[ModelMetacriticCredit]],
    'official_site': NotRequired[str],
}, total=False)

ModelMetacriticCredit = TypedDict('ModelMetacriticCredit', {
    'name': NotRequired[str],
    'role': NotRequired[str],
}, total=False)

ModelMetacriticPlatform = TypedDict('ModelMetacriticPlatform', {
    'id': NotRequired[int],
    'is_lead': NotRequired[bool],
    'metascore': NotRequired[ModelMetacriticScoreSummary],
    'name': NotRequired[str],
    'release_date': NotRequired[str],
}, total=False)

ModelMetacriticGenre = TypedDict('ModelMetacriticGenre', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelMetacriticBrowseResponseDoc = TypedDict('ModelMetacriticBrowseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMetacriticBrowseResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMetacriticBrowseResponse = TypedDict('ModelMetacriticBrowseResponse', {
    'genre': NotRequired[str],
    'items': NotRequired[list[ModelMetacriticBrowseItem]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMetacriticBrowseItem = TypedDict('ModelMetacriticBrowseItem', {
    'description': NotRequired[str],
    'genres': NotRequired[list[ModelMetacriticGenre]],
    'id': NotRequired[int],
    'image': NotRequired[str],
    'metascore': NotRequired[ModelMetacriticScoreSummary],
    'premiere_year': NotRequired[int],
    'rating': NotRequired[str],
    'release_date': NotRequired[str],
    'season_count': NotRequired[int],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'user_score': NotRequired[float],
}, total=False)

MetacriticBrowseResponse = ModelMetacriticBrowseResponseDoc
MetacriticBrowseParams = TypedDict('MetacriticBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['game', 'movie', 'tv']],
    'genre': NotRequired[str],
    'sort': NotRequired[Literal['score', 'popularity', 'release_date', 'oldest']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

MetacriticGameResponse = ModelMetacriticProductResponseDoc
MetacriticGameParams = TypedDict('MetacriticGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

MetacriticGameCriticReviewsResponse = ModelMetacriticCriticReviewsResponseDoc
MetacriticGameCriticReviewsParams = TypedDict('MetacriticGameCriticReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticGameUserReviewsResponse = ModelMetacriticUserReviewsResponseDoc
MetacriticGameUserReviewsParams = TypedDict('MetacriticGameUserReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

MetacriticMovieResponse = ModelMetacriticProductResponseDoc
MetacriticMovieParams = TypedDict('MetacriticMovieParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

MetacriticMovieCriticReviewsResponse = ModelMetacriticCriticReviewsResponseDoc
MetacriticMovieCriticReviewsParams = TypedDict('MetacriticMovieCriticReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticMovieUserReviewsResponse = ModelMetacriticUserReviewsResponseDoc
MetacriticMovieUserReviewsParams = TypedDict('MetacriticMovieUserReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

MetacriticTvResponse = ModelMetacriticProductResponseDoc
MetacriticTvParams = TypedDict('MetacriticTvParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

MetacriticTvCriticReviewsResponse = ModelMetacriticCriticReviewsResponseDoc
MetacriticTvCriticReviewsParams = TypedDict('MetacriticTvCriticReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticTvUserReviewsResponse = ModelMetacriticUserReviewsResponseDoc
MetacriticTvUserReviewsParams = TypedDict('MetacriticTvUserReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

class MetacriticGroup:
    @overload
    def browse(self, **params: Unpack[MetacriticBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[MetacriticBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[MetacriticBrowseDefaultParams]) -> MetacriticBrowseResponse: ...
    @overload
    def game(self, **params: Unpack[MetacriticGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[MetacriticGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[MetacriticGameDefaultParams]) -> MetacriticGameResponse: ...
    @overload
    def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsTextResponseParams]) -> str: ...
    @overload
    def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsDefaultParams]) -> MetacriticGameCriticReviewsResponse: ...
    @overload
    def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsTextResponseParams]) -> str: ...
    @overload
    def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsDefaultParams]) -> MetacriticGameUserReviewsResponse: ...
    @overload
    def movie(self, **params: Unpack[MetacriticMovieStreamParams]) -> BinaryIO: ...
    @overload
    def movie(self, **params: Unpack[MetacriticMovieTextResponseParams]) -> str: ...
    @overload
    def movie(self, **params: Unpack[MetacriticMovieDefaultParams]) -> MetacriticMovieResponse: ...
    @overload
    def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsTextResponseParams]) -> str: ...
    @overload
    def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsDefaultParams]) -> MetacriticMovieCriticReviewsResponse: ...
    @overload
    def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsTextResponseParams]) -> str: ...
    @overload
    def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsDefaultParams]) -> MetacriticMovieUserReviewsResponse: ...
    @overload
    def tv(self, **params: Unpack[MetacriticTvStreamParams]) -> BinaryIO: ...
    @overload
    def tv(self, **params: Unpack[MetacriticTvTextResponseParams]) -> str: ...
    @overload
    def tv(self, **params: Unpack[MetacriticTvDefaultParams]) -> MetacriticTvResponse: ...
    @overload
    def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsTextResponseParams]) -> str: ...
    @overload
    def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsDefaultParams]) -> MetacriticTvCriticReviewsResponse: ...
    @overload
    def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsTextResponseParams]) -> str: ...
    @overload
    def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsDefaultParams]) -> MetacriticTvUserReviewsResponse: ...

OperationId = Literal[
    'metacritic-browse',
    'metacritic-game',
    'metacritic-game-critic-reviews',
    'metacritic-game-user-reviews',
    'metacritic-movie',
    'metacritic-movie-critic-reviews',
    'metacritic-movie-user-reviews',
    'metacritic-tv',
    'metacritic-tv-critic-reviews',
    'metacritic-tv-user-reviews',
]

class CrawloraClient:
    metacritic: MetacriticGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['metacritic-browse'],
        params: MetacriticBrowseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['metacritic-game'],
        params: MetacriticGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['metacritic-game-critic-reviews'],
        params: MetacriticGameCriticReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticGameCriticReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['metacritic-game-user-reviews'],
        params: MetacriticGameUserReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticGameUserReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['metacritic-movie'],
        params: MetacriticMovieParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticMovieResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['metacritic-movie-critic-reviews'],
        params: MetacriticMovieCriticReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticMovieCriticReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['metacritic-movie-user-reviews'],
        params: MetacriticMovieUserReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticMovieUserReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['metacritic-tv'],
        params: MetacriticTvParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticTvResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['metacritic-tv-critic-reviews'],
        params: MetacriticTvCriticReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticTvCriticReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['metacritic-tv-user-reviews'],
        params: MetacriticTvUserReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticTvUserReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['metacritic-browse'],
        params: MetacriticBrowseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['metacritic-game'],
        params: MetacriticGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['metacritic-game-critic-reviews'],
        params: MetacriticGameCriticReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticGameCriticReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['metacritic-game-user-reviews'],
        params: MetacriticGameUserReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticGameUserReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['metacritic-movie'],
        params: MetacriticMovieParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticMovieResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['metacritic-movie-critic-reviews'],
        params: MetacriticMovieCriticReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticMovieCriticReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['metacritic-movie-user-reviews'],
        params: MetacriticMovieUserReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticMovieUserReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['metacritic-tv'],
        params: MetacriticTvParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticTvResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['metacritic-tv-critic-reviews'],
        params: MetacriticTvCriticReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticTvCriticReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['metacritic-tv-user-reviews'],
        params: MetacriticTvUserReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MetacriticTvUserReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class MetacriticClient(CrawloraClient):
    def __enter__(self) -> MetacriticClient: ...
    @overload
    def browse(self, **params: Unpack[MetacriticBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[MetacriticBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[MetacriticBrowseDefaultParams]) -> MetacriticBrowseResponse: ...
    @overload
    def game(self, **params: Unpack[MetacriticGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[MetacriticGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[MetacriticGameDefaultParams]) -> MetacriticGameResponse: ...
    @overload
    def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsTextResponseParams]) -> str: ...
    @overload
    def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsDefaultParams]) -> MetacriticGameCriticReviewsResponse: ...
    @overload
    def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsTextResponseParams]) -> str: ...
    @overload
    def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsDefaultParams]) -> MetacriticGameUserReviewsResponse: ...
    @overload
    def movie(self, **params: Unpack[MetacriticMovieStreamParams]) -> BinaryIO: ...
    @overload
    def movie(self, **params: Unpack[MetacriticMovieTextResponseParams]) -> str: ...
    @overload
    def movie(self, **params: Unpack[MetacriticMovieDefaultParams]) -> MetacriticMovieResponse: ...
    @overload
    def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsTextResponseParams]) -> str: ...
    @overload
    def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsDefaultParams]) -> MetacriticMovieCriticReviewsResponse: ...
    @overload
    def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsTextResponseParams]) -> str: ...
    @overload
    def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsDefaultParams]) -> MetacriticMovieUserReviewsResponse: ...
    @overload
    def tv(self, **params: Unpack[MetacriticTvStreamParams]) -> BinaryIO: ...
    @overload
    def tv(self, **params: Unpack[MetacriticTvTextResponseParams]) -> str: ...
    @overload
    def tv(self, **params: Unpack[MetacriticTvDefaultParams]) -> MetacriticTvResponse: ...
    @overload
    def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsTextResponseParams]) -> str: ...
    @overload
    def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsDefaultParams]) -> MetacriticTvCriticReviewsResponse: ...
    @overload
    def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsTextResponseParams]) -> str: ...
    @overload
    def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsDefaultParams]) -> MetacriticTvUserReviewsResponse: ...

class AsyncMetacriticClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncMetacriticClient: ...
    metacritic: _AsyncMetacriticGroup
    @overload
    async def browse(self, **params: Unpack[MetacriticBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[MetacriticBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[MetacriticBrowseDefaultParams]) -> MetacriticBrowseResponse: ...
    @overload
    async def game(self, **params: Unpack[MetacriticGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[MetacriticGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[MetacriticGameDefaultParams]) -> MetacriticGameResponse: ...
    @overload
    async def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsTextResponseParams]) -> str: ...
    @overload
    async def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsDefaultParams]) -> MetacriticGameCriticReviewsResponse: ...
    @overload
    async def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsTextResponseParams]) -> str: ...
    @overload
    async def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsDefaultParams]) -> MetacriticGameUserReviewsResponse: ...
    @overload
    async def movie(self, **params: Unpack[MetacriticMovieStreamParams]) -> BinaryIO: ...
    @overload
    async def movie(self, **params: Unpack[MetacriticMovieTextResponseParams]) -> str: ...
    @overload
    async def movie(self, **params: Unpack[MetacriticMovieDefaultParams]) -> MetacriticMovieResponse: ...
    @overload
    async def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsTextResponseParams]) -> str: ...
    @overload
    async def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsDefaultParams]) -> MetacriticMovieCriticReviewsResponse: ...
    @overload
    async def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsTextResponseParams]) -> str: ...
    @overload
    async def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsDefaultParams]) -> MetacriticMovieUserReviewsResponse: ...
    @overload
    async def tv(self, **params: Unpack[MetacriticTvStreamParams]) -> BinaryIO: ...
    @overload
    async def tv(self, **params: Unpack[MetacriticTvTextResponseParams]) -> str: ...
    @overload
    async def tv(self, **params: Unpack[MetacriticTvDefaultParams]) -> MetacriticTvResponse: ...
    @overload
    async def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsTextResponseParams]) -> str: ...
    @overload
    async def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsDefaultParams]) -> MetacriticTvCriticReviewsResponse: ...
    @overload
    async def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsTextResponseParams]) -> str: ...
    @overload
    async def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsDefaultParams]) -> MetacriticTvUserReviewsResponse: ...

class _AsyncMetacriticGroup:
    @overload
    async def browse(self, **params: Unpack[MetacriticBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[MetacriticBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[MetacriticBrowseDefaultParams]) -> MetacriticBrowseResponse: ...
    @overload
    async def game(self, **params: Unpack[MetacriticGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[MetacriticGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[MetacriticGameDefaultParams]) -> MetacriticGameResponse: ...
    @overload
    async def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsTextResponseParams]) -> str: ...
    @overload
    async def game_critic_reviews(self, **params: Unpack[MetacriticGameCriticReviewsDefaultParams]) -> MetacriticGameCriticReviewsResponse: ...
    @overload
    async def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsTextResponseParams]) -> str: ...
    @overload
    async def game_user_reviews(self, **params: Unpack[MetacriticGameUserReviewsDefaultParams]) -> MetacriticGameUserReviewsResponse: ...
    @overload
    async def movie(self, **params: Unpack[MetacriticMovieStreamParams]) -> BinaryIO: ...
    @overload
    async def movie(self, **params: Unpack[MetacriticMovieTextResponseParams]) -> str: ...
    @overload
    async def movie(self, **params: Unpack[MetacriticMovieDefaultParams]) -> MetacriticMovieResponse: ...
    @overload
    async def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsTextResponseParams]) -> str: ...
    @overload
    async def movie_critic_reviews(self, **params: Unpack[MetacriticMovieCriticReviewsDefaultParams]) -> MetacriticMovieCriticReviewsResponse: ...
    @overload
    async def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsTextResponseParams]) -> str: ...
    @overload
    async def movie_user_reviews(self, **params: Unpack[MetacriticMovieUserReviewsDefaultParams]) -> MetacriticMovieUserReviewsResponse: ...
    @overload
    async def tv(self, **params: Unpack[MetacriticTvStreamParams]) -> BinaryIO: ...
    @overload
    async def tv(self, **params: Unpack[MetacriticTvTextResponseParams]) -> str: ...
    @overload
    async def tv(self, **params: Unpack[MetacriticTvDefaultParams]) -> MetacriticTvResponse: ...
    @overload
    async def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsTextResponseParams]) -> str: ...
    @overload
    async def tv_critic_reviews(self, **params: Unpack[MetacriticTvCriticReviewsDefaultParams]) -> MetacriticTvCriticReviewsResponse: ...
    @overload
    async def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsTextResponseParams]) -> str: ...
    @overload
    async def tv_user_reviews(self, **params: Unpack[MetacriticTvUserReviewsDefaultParams]) -> MetacriticTvUserReviewsResponse: ...

MetacriticBrowseDefaultParams = TypedDict('MetacriticBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['game', 'movie', 'tv']],
    'genre': NotRequired[str],
    'sort': NotRequired[Literal['score', 'popularity', 'release_date', 'oldest']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

MetacriticBrowseTextResponseParams = TypedDict('MetacriticBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['game', 'movie', 'tv']],
    'genre': NotRequired[str],
    'sort': NotRequired[Literal['score', 'popularity', 'release_date', 'oldest']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

MetacriticBrowseStreamParams = TypedDict('MetacriticBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['game', 'movie', 'tv']],
    'genre': NotRequired[str],
    'sort': NotRequired[Literal['score', 'popularity', 'release_date', 'oldest']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

MetacriticGameDefaultParams = TypedDict('MetacriticGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

MetacriticGameTextResponseParams = TypedDict('MetacriticGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

MetacriticGameStreamParams = TypedDict('MetacriticGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

MetacriticGameCriticReviewsDefaultParams = TypedDict('MetacriticGameCriticReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticGameCriticReviewsTextResponseParams = TypedDict('MetacriticGameCriticReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticGameCriticReviewsStreamParams = TypedDict('MetacriticGameCriticReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticGameUserReviewsDefaultParams = TypedDict('MetacriticGameUserReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

MetacriticGameUserReviewsTextResponseParams = TypedDict('MetacriticGameUserReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

MetacriticGameUserReviewsStreamParams = TypedDict('MetacriticGameUserReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

MetacriticMovieDefaultParams = TypedDict('MetacriticMovieDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

MetacriticMovieTextResponseParams = TypedDict('MetacriticMovieTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

MetacriticMovieStreamParams = TypedDict('MetacriticMovieStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

MetacriticMovieCriticReviewsDefaultParams = TypedDict('MetacriticMovieCriticReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticMovieCriticReviewsTextResponseParams = TypedDict('MetacriticMovieCriticReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticMovieCriticReviewsStreamParams = TypedDict('MetacriticMovieCriticReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticMovieUserReviewsDefaultParams = TypedDict('MetacriticMovieUserReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

MetacriticMovieUserReviewsTextResponseParams = TypedDict('MetacriticMovieUserReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

MetacriticMovieUserReviewsStreamParams = TypedDict('MetacriticMovieUserReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

MetacriticTvDefaultParams = TypedDict('MetacriticTvDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

MetacriticTvTextResponseParams = TypedDict('MetacriticTvTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

MetacriticTvStreamParams = TypedDict('MetacriticTvStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

MetacriticTvCriticReviewsDefaultParams = TypedDict('MetacriticTvCriticReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticTvCriticReviewsTextResponseParams = TypedDict('MetacriticTvCriticReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticTvCriticReviewsStreamParams = TypedDict('MetacriticTvCriticReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'publication']],
}, total=False)

MetacriticTvUserReviewsDefaultParams = TypedDict('MetacriticTvUserReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

MetacriticTvUserReviewsTextResponseParams = TypedDict('MetacriticTvUserReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)

MetacriticTvUserReviewsStreamParams = TypedDict('MetacriticTvUserReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[Literal['date', 'score', 'helpful']],
}, total=False)
