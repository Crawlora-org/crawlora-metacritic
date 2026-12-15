import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class MetacriticClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-metacritic-js/0.1.0" });
    this["browse"] = (...args) => this.request("metacritic-browse", ...args);
    this["game"] = (...args) => this.request("metacritic-game", ...args);
    this["gameCriticReviews"] = (...args) => this.request("metacritic-game-critic-reviews", ...args);
    this["gameUserReviews"] = (...args) => this.request("metacritic-game-user-reviews", ...args);
    this["movie"] = (...args) => this.request("metacritic-movie", ...args);
    this["movieCriticReviews"] = (...args) => this.request("metacritic-movie-critic-reviews", ...args);
    this["movieUserReviews"] = (...args) => this.request("metacritic-movie-user-reviews", ...args);
    this["tv"] = (...args) => this.request("metacritic-tv", ...args);
    this["tvCriticReviews"] = (...args) => this.request("metacritic-tv-critic-reviews", ...args);
    this["tvUserReviews"] = (...args) => this.request("metacritic-tv-user-reviews", ...args);
  }
}

export { MetacriticClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default MetacriticClient;
