# free-agents-bench

English | [Español](README.es.md)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-stdlib%20only-brightgreen)
![License](https://img.shields.io/badge/license-AGPL--3.0-blue)

**free-agents-bench** runs the same battery of small, objective tests against free-tier models and agents, and writes a report that says which ones are usable for real work and which ones are not.

## Why

Free model catalogs change every week. Model pages claim 128k context, tool calling and vision; the API often answers `200` on `/models` and then fails on the first chat call. This bench measures what actually happens: latency, JSON validity, code that runs, tool calls, long context, Spanish output, streaming, and vision, one call at a time with the same prompts.

## Architecture

```mermaid
flowchart LR
    CAT[targets.py catalog] --> CORE[core.py HTTP tests, stdlib only]
    CAT --> AG[agent.py OpenCode agent tests]
    CORE --> LOCAL[local gateway, OpenAI-compatible]
    CORE --> REMOTE[provider APIs]
    CORE -. ssh + stdin .-> SRV[your server, keys stay there]
    AG --> SAND[temp dir: generated code is run with unittest]
    CORE --> RAW[results.json raw, not published]
    AG --> RAW
    RAW --> REP[report.py]
    REP --> DOC[docs/RESULTS.md]
```

- `core.py` is self-contained (stdlib only) so it can be shipped over SSH to a server that holds the keys. Keys are read from an env file on that host and never printed.
- At most 2 concurrent requests per provider, a 60 s timeout and one retry on 429/5xx.
- Agent tests (`agent.py`) let OpenCode write code in a temporary folder and then run `unittest discover` over it. A pass means the generated code runs, not only that the model answered.
- Failure reasons are kept per cell and redacted before publication (URLs, IPs and account IDs).

## What each test measures

| Test | Checks |
|---|---|
| `models` | the provider lists models (not a proof that chat works) |
| `ping` | a minimal chat completion works |
| `json` | the reply is only a JSON object with the requested keys |
| `code` | a generated `merge_intervals` function passes its unit tests |
| `tools` | the model emits a real `tool_calls` entry |
| `longctx` | the model finds a planted fact in a ~100k-character context |
| `spanish` | a short explanation in Spanish, not English |
| `stream` | the streamed response arrives in chunks and ends cleanly |
| `vision` | the model reads the number in a small synthetic test image |
| `embed`, `genai_image`, `genai_asr` | embeddings, image generation and speech-to-text endpoints |
| `ping_opencode`, `agent` | OpenCode runs a one-shot task end to end |

## Usage

```sh
export OMNIROUTE_URL=http://localhost:4000/v1   # your local OpenAI-compatible gateway
export NVIDIA_API_KEY=...                       # only for the NVIDIA direct tests
python3 bench.py --phase local                  # local gateway + NVIDIA direct
python3 bench.py --phase agents --only opencode # OpenCode agent tests
BENCH_SSH_HOST=user@your-server BENCH_ENVFILE='~/keys.env' python3 bench.py --phase server
python3 bench.py --only groq                    # filter targets by name
```

Results are written to `results.json` (ignored by git) and rendered to `docs/RESULTS.md`.

## Results

Snapshot of 2026-12-10 (timeout 60 s, at most 2 concurrent requests per provider). Verdict rule: `USAR` when at least 85 % of the scored tests pass, `USAR CON CAUTELA` from 50 %, and `NO USAR` below that or when the first ping fails. Full per-test tables and failure reasons are in [docs/RESULTS.md](docs/RESULTS.md).

| Model | Tests OK | Median latency (OK) | Verdict |
|---|---|---|---|
| `omniroute:claude-go` | 6 de 7 | 1.1s | USAR (falla: tools) |
| `omniroute:mega-free` | 7 de 7 | 1.1s | USAR |
| `omniroute:groq/openai/gpt-oss-120b` | 0 de 7 | — | NO USAR |
| `omniroute:gemini/gemini-2.5-flash` | 8 de 8 | 1.5s | USAR |
| `omniroute:openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` | 7 de 7 | 5.0s | USAR |
| `omniroute:openrouter/nvidia/nemotron-3.5-super-vl:free` | 8 de 8 | 2.6s | USAR |
| `omniroute:openrouter/google/gemma-4-31b-it:free` | 3 de 8 | 12.2s | NO USAR |
| `omniroute:openrouter/openrouter/free` | 7 de 7 | 2.9s | USAR |
| `omniroute:cerebras/zai-glm-4.7` | 0 de 7 | — | NO USAR |
| `omniroute:cerebras/gemma-4-31b` | 0 de 7 | — | NO USAR |
| `omniroute:cerebras/gpt-oss-120b` | 0 de 7 | — | NO USAR |
| `omniroute:nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b` | 8 de 8 | 2.3s | USAR |
| `nvidia:moonshotai/kimi-k3.1-pro` | 4 de 7 | 38.2s | USAR CON CAUTELA (falla: ping, json, code) |
| `nvidia:nvidia/nemotron-3-ultra-550b-a55b` | 7 de 7 | 2.6s | USAR |
| `nvidia:nvidia/nemotron-3.5-super-vl-120b-a12b` | 8 de 8 | 2.4s | USAR |
| `nvidia:poolside/laguna-xs-2.1` | 7 de 7 | 1.9s | USAR |
| `nvidia:mistralai/mistral-large-4-1t-a52b` | 3 de 7 | 39.9s | NO USAR |
| `nvidia:nemotron-3.5-embed-8b` | 1 de 1 | 0.3s | USAR |
| `nvidia-genai:flux_1-schnell` | 0 de 1 | — | NO USAR |
| `nvidia-genai:qwen-image` | 0 de 1 | — | NO USAR |
| `nvidia-genai:whisper-large-v3` | 0 de 1 | — | NO USAR |
| `nvidia:minimaxai/minimax-m3.1-flash` | 0 de 7 | — | NO USAR |
| `opencode:opencode/longcat-2.5-free` | 0 de 2 | — | NO USAR |
| `opencode:opencode/glm-5.3-flash-free` | 0 de 2 | — | NO USAR |
| `opencode:openrouter/openrouter/free` | 2 de 2 | 25.9s | USAR |
| `opencode:opencode/hy4-flash-free` | 2 de 2 | 22.7s | USAR |
| `opencode:opencode/deepseek-v4.1-flash-free` | 2 de 2 | 17.1s | USAR |
| `opencode:opencode/nemotron-3.5-lightning-free` | 2 de 2 | 14.2s | USAR |
| `opencode:nvidia/moonshotai/kimi-k3.1-pro` | 2 de 2 | 125.5s | USAR |
| `srv-groq:openai/gpt-oss-120b` | 6 de 7 | 0.7s | USAR (falla: longctx) |
| `srv-groq:llama-3.3-70b-versatile` | 0 de 7 | — | NO USAR |
| `srv-cerebras:gpt-oss-120b` | 0 de 7 | — | NO USAR |
| `srv-cerebras:zai-glm-4.7` | 0 de 7 | — | NO USAR |
| `srv-cerebras:qwen-3.8-27b` | 0 de 7 | — | NO USAR |
| `srv-mistral:mistral-small-latest` | 0 de 7 | — | NO USAR |
| `srv-mistral:mistral-medium-latest` | 0 de 7 | — | NO USAR |
| `srv-gemini:gemini-2.5-flash` | 8 de 8 | 1.5s | USAR |
| `srv-gemini:gemma-4-31b-it` | 5 de 8 | 19.5s | USAR CON CAUTELA (falla: ping, code, longctx) |
| `srv-deepinfra:deepseek-ai/DeepSeek-V4-Flash` | 0 de 7 | — | NO USAR |
| `srv-deepinfra:openai/gpt-oss-20b` | 0 de 7 | — | NO USAR |
| `srv-deepinfra:nvidia/NVIDIA-Nemotron-3.5-Super-VL` | 0 de 8 | — | NO USAR |
| `srv-featherless:openai/gpt-oss-120b` | 0 de 7 | — | NO USAR |
| `srv-featherless:zai-org/GLM-5.3-Flash` | 0 de 7 | — | NO USAR |
| `srv-chutes:deepseek-ai/DeepSeek-V4.1-Flash-1017` | 0 de 7 | — | NO USAR |
| `srv-chutes:google/gemma-4-26B-A4B-it-TEE` | 0 de 8 | — | NO USAR |


Reading the table: a model with `NO USAR` and many 402 or 404 errors is usually a billing or catalog problem on that provider, not a capability problem. Latencies are from one machine on one day.

## Configuration decisions

- **Stdlib only.** No `requests`, no SDK. The same file runs locally and on a server.
- **Keys never go into the repo or the output.** They are read from environment variables or an env file on the host that calls the APIs, and redacted from failure reasons.
- **Polite to providers.** A concurrency cap per provider and one retry on 429/5xx.
- **Honest verdicts.** A model that answers `/models` but fails chat is reported as failing.

## What is not included

- Raw `results.json` (it contains full model outputs from my own accounts).
- Tests against private bots and self-hosted agent containers. They are specific to my infrastructure and are not part of this public bench.
- Account names, organization IDs, endpoints of my own services and any API keys.

## License

[AGPL-3.0](LICENSE).
