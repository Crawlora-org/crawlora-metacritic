import { MetacriticClient } from "../src/index.js";

const client = new MetacriticClient({ apiKey: "test-key" });
void client.browse({"type": "game"});
void client.request("metacritic-browse", {"type": "game"});
const streamResponse: Promise<Response> = client.request("metacritic-browse", {"type": "game"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("metacritic-browse", {"type": "game"}, { responseType: "stream" });
const directStream: Promise<Response> = client.browse({"type": "game"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("metacritic-browse", {"type": "game", "genre": "sample", "sort": "score", "page": 1, "per_page": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("metacritic-browse", {"type": "game"}, { responseType: "text" });
void rawText;



// @ts-expect-error The selected operation requires its documented params.
void client.browse();
