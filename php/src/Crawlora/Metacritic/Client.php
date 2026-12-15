<?php

declare(strict_types=1);

namespace Crawlora\Metacritic;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'metacritic';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 10;
    public const OPERATION_IDS = ["metacritic-browse", "metacritic-game", "metacritic-game-critic-reviews", "metacritic-game-user-reviews", "metacritic-movie", "metacritic-movie-critic-reviews", "metacritic-movie-user-reviews", "metacritic-tv", "metacritic-tv-critic-reviews", "metacritic-tv-user-reviews"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"metacritic-browse": {"bodyParam": null, "bodyRequired": false, "id": "metacritic-browse", "method": "GET", "params": [{"description": "Content type", "enum": ["game", "movie", "tv"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "game"}, {"description": "Genre filter (e.g. Action)", "in": "query", "name": "genre", "type": "string"}, {"description": "Sort order", "enum": ["score", "popularity", "release_date", "oldest"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page (default 24, max 100)", "in": "query", "name": "per_page", "type": "integer"}], "path": "/metacritic/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["game", "movie", "tv"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "genre", "type": "string"}, {"enum": ["score", "popularity", "release_date", "oldest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "metacritic-game": {"bodyParam": null, "bodyRequired": false, "id": "metacritic-game", "method": "GET", "params": [{"description": "Metacritic game slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "elden-ring"}], "path": "/metacritic/game/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "metacritic-game-critic-reviews": {"bodyParam": null, "bodyRequired": false, "id": "metacritic-game-critic-reviews", "method": "GET", "params": [{"description": "Metacritic game slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "elden-ring"}, {"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page (default 20, max 50)", "in": "query", "name": "per_page", "type": "integer"}, {"description": "Sort order", "enum": ["date", "score", "publication"], "in": "query", "name": "sort", "type": "string"}], "path": "/metacritic/game/{slug}/critic-reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}, {"enum": ["date", "score", "publication"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "metacritic-game-user-reviews": {"bodyParam": null, "bodyRequired": false, "id": "metacritic-game-user-reviews", "method": "GET", "params": [{"description": "Metacritic game slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "elden-ring"}, {"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page (default 20, max 50)", "in": "query", "name": "per_page", "type": "integer"}, {"description": "Sort order", "enum": ["date", "score", "helpful"], "in": "query", "name": "sort", "type": "string"}], "path": "/metacritic/game/{slug}/user-reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}, {"enum": ["date", "score", "helpful"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "metacritic-movie": {"bodyParam": null, "bodyRequired": false, "id": "metacritic-movie", "method": "GET", "params": [{"description": "Metacritic movie slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "oppenheimer"}], "path": "/metacritic/movie/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "metacritic-movie-critic-reviews": {"bodyParam": null, "bodyRequired": false, "id": "metacritic-movie-critic-reviews", "method": "GET", "params": [{"description": "Metacritic movie slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "oppenheimer"}, {"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page (default 20, max 50)", "in": "query", "name": "per_page", "type": "integer"}, {"description": "Sort order", "enum": ["date", "score", "publication"], "in": "query", "name": "sort", "type": "string"}], "path": "/metacritic/movie/{slug}/critic-reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}, {"enum": ["date", "score", "publication"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "metacritic-movie-user-reviews": {"bodyParam": null, "bodyRequired": false, "id": "metacritic-movie-user-reviews", "method": "GET", "params": [{"description": "Metacritic movie slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "oppenheimer"}, {"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page (default 20, max 50)", "in": "query", "name": "per_page", "type": "integer"}, {"description": "Sort order", "enum": ["date", "score", "helpful"], "in": "query", "name": "sort", "type": "string"}], "path": "/metacritic/movie/{slug}/user-reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}, {"enum": ["date", "score", "helpful"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "metacritic-tv": {"bodyParam": null, "bodyRequired": false, "id": "metacritic-tv", "method": "GET", "params": [{"description": "Metacritic TV show slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "shogun"}], "path": "/metacritic/tv/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "metacritic-tv-critic-reviews": {"bodyParam": null, "bodyRequired": false, "id": "metacritic-tv-critic-reviews", "method": "GET", "params": [{"description": "Metacritic TV show slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "shogun"}, {"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page (default 20, max 50)", "in": "query", "name": "per_page", "type": "integer"}, {"description": "Sort order", "enum": ["date", "score", "publication"], "in": "query", "name": "sort", "type": "string"}], "path": "/metacritic/tv/{slug}/critic-reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}, {"enum": ["date", "score", "publication"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "metacritic-tv-user-reviews": {"bodyParam": null, "bodyRequired": false, "id": "metacritic-tv-user-reviews", "method": "GET", "params": [{"description": "Metacritic TV show slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "shogun"}, {"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page (default 20, max 50)", "in": "query", "name": "per_page", "type": "integer"}, {"description": "Sort order", "enum": ["date", "score", "helpful"], "in": "query", "name": "sort", "type": "string"}], "path": "/metacritic/tv/{slug}/user-reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}, {"enum": ["date", "score", "helpful"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-metacritic-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("metacritic-browse", $params, $responseType);
    }
    public function game(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("metacritic-game", $params, $responseType);
    }
    public function game_critic_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("metacritic-game-critic-reviews", $params, $responseType);
    }
    public function game_user_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("metacritic-game-user-reviews", $params, $responseType);
    }
    public function movie(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("metacritic-movie", $params, $responseType);
    }
    public function movie_critic_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("metacritic-movie-critic-reviews", $params, $responseType);
    }
    public function movie_user_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("metacritic-movie-user-reviews", $params, $responseType);
    }
    public function tv(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("metacritic-tv", $params, $responseType);
    }
    public function tv_critic_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("metacritic-tv-critic-reviews", $params, $responseType);
    }
    public function tv_user_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("metacritic-tv-user-reviews", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
