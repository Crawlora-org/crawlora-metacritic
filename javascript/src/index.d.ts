import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class MetacriticClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  browse(params: OperationParamsMap["metacritic-browse"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  game(params: OperationParamsMap["metacritic-game"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gameCriticReviews(params: OperationParamsMap["metacritic-game-critic-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gameUserReviews(params: OperationParamsMap["metacritic-game-user-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  movie(params: OperationParamsMap["metacritic-movie"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  movieCriticReviews(params: OperationParamsMap["metacritic-movie-critic-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  movieUserReviews(params: OperationParamsMap["metacritic-movie-user-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tv(params: OperationParamsMap["metacritic-tv"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tvCriticReviews(params: OperationParamsMap["metacritic-tv-critic-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tvUserReviews(params: OperationParamsMap["metacritic-tv-user-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  browse(params: OperationParamsMap["metacritic-browse"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  game(params: OperationParamsMap["metacritic-game"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gameCriticReviews(params: OperationParamsMap["metacritic-game-critic-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gameUserReviews(params: OperationParamsMap["metacritic-game-user-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  movie(params: OperationParamsMap["metacritic-movie"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  movieCriticReviews(params: OperationParamsMap["metacritic-movie-critic-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  movieUserReviews(params: OperationParamsMap["metacritic-movie-user-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tv(params: OperationParamsMap["metacritic-tv"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tvCriticReviews(params: OperationParamsMap["metacritic-tv-critic-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tvUserReviews(params: OperationParamsMap["metacritic-tv-user-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  browse(...args: OperationRequestArgs<"metacritic-browse">): Promise<OperationResponseMap["metacritic-browse"]>;
  game(...args: OperationRequestArgs<"metacritic-game">): Promise<OperationResponseMap["metacritic-game"]>;
  gameCriticReviews(...args: OperationRequestArgs<"metacritic-game-critic-reviews">): Promise<OperationResponseMap["metacritic-game-critic-reviews"]>;
  gameUserReviews(...args: OperationRequestArgs<"metacritic-game-user-reviews">): Promise<OperationResponseMap["metacritic-game-user-reviews"]>;
  movie(...args: OperationRequestArgs<"metacritic-movie">): Promise<OperationResponseMap["metacritic-movie"]>;
  movieCriticReviews(...args: OperationRequestArgs<"metacritic-movie-critic-reviews">): Promise<OperationResponseMap["metacritic-movie-critic-reviews"]>;
  movieUserReviews(...args: OperationRequestArgs<"metacritic-movie-user-reviews">): Promise<OperationResponseMap["metacritic-movie-user-reviews"]>;
  tv(...args: OperationRequestArgs<"metacritic-tv">): Promise<OperationResponseMap["metacritic-tv"]>;
  tvCriticReviews(...args: OperationRequestArgs<"metacritic-tv-critic-reviews">): Promise<OperationResponseMap["metacritic-tv-critic-reviews"]>;
  tvUserReviews(...args: OperationRequestArgs<"metacritic-tv-user-reviews">): Promise<OperationResponseMap["metacritic-tv-user-reviews"]>;
}
export { MetacriticClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default MetacriticClient;
