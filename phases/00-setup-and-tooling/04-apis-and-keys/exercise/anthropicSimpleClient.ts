import Anthropic from "@anthropic-ai/sdk";
import path from "path";
import dotenv from "dotenv";
import {fileURLToPath} from "url";


const __dirname = path.dirname(fileURLToPath(import.meta.url));
dotenv.config({ path: path.resolve(__dirname, "../../../../.env") });

const client = new Anthropic();

const response = await client.messages.create({
    model: "claude-sonnet-5",
    max_tokens: 256,
    messages: [{role: "user", content: "What is neural network in one sentence?"}]
}
);

console.log(response.content[0].text);