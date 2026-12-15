import { MetacriticClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MetacriticClient({ apiKey });

  const browse = await client.browse({ type: "game", per_page: 5 });
  console.log("browse", browse);
  const game = await client.game({ slug: "elden-ring" });
  console.log("game", game);
