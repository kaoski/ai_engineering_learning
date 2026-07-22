import os
import urllib.request
import json
from pathlib import Path
from dotenv import load_dotenv
import truststore

truststore.inject_into_ssl()

env_path = Path(__file__).resolve().parents[4] / ".env"
load_dotenv(env_path)


url="https://api.anthropic.com/v1/messages"

headers = {
    "Content-Type": "application/json",
    "x-api-key": os.environ["ANTHROPIC_API_KEY"],
    "anthropic-version":""
}

body = json.dumps({
    "model":"claude-sonnet-5",
    "max_tokens": 256,
    "messages": [{"role":"user", "content": "What is neural network in one sentence?"}]
}).encode()

req = urllib.request.Request(url, data=body, headers=headers, method="POST")
try:
    with urllib.request.urlopen(req) as resp:
        result = json.loads(resp.read())
        print(result["content"][0]["text"])
except urllib.error.HTTPError as e:
    print("Status:", e.code)
    print("Body:", e.read().decode())
