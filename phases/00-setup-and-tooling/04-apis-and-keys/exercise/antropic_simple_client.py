import anthropic
from pathlib import Path
from dotenv import load_dotenv
import truststore

truststore.inject_into_ssl()

env_path = Path(__file__).resolve().parents[4] / ".env"
load_dotenv(env_path)

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=256,
    messages=[{"role":"user", "content":"What is neural network in one sentence?"}]
)

print(response.content[0].text)