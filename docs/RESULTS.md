# Resultados — free-agents-bench

Generado: 2026-12-10 08:58:59 · timeout 60s por llamada · max 2 peticiones simultaneas por proveedor · 1 reintento ante 429/5xx

Celdas: `OK <latencia>` / `FAIL <latencia>` / `·` = no aplica. Latencia = de la llamada de esa prueba.

## A) OmniRoute local

| objetivo | models | ping | json | code | tools | longctx | spanish | stream | vision |
|---|---|---|---|---|---|---|---|---|---|
| `omniroute:/models` | OK 0.6s | · | · | · | · | · | · | · | · |
| `omniroute:claude-go` | · | OK 0.6s | OK 1.0s | OK 1.1s | FAIL 1.6s | OK 3.0s | OK 1.1s | OK 1.3s | · |
| `omniroute:mega-free` | · | OK 1.7s | OK 1.1s | OK 1.4s | OK 0.7s | OK 2.8s | OK 0.9s | OK 0.6s | · |
| `omniroute:groq/openai/gpt-oss-120b` | · | FAIL 0.0s | FAIL 0.1s | FAIL 0.0s | FAIL 0.1s | FAIL 0.1s | FAIL 0.1s | FAIL 0.1s | · |
| `omniroute:gemini/gemini-2.5-flash` | · | OK 1.2s | OK 1.2s | OK 1.7s | OK 0.7s | OK 2.2s | OK 6.5s | OK 7.5s | OK 1.3s |
| `omniroute:openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` | · | OK 2.7s | OK 4.6s | OK 5.9s | OK 1.7s | OK 5.0s | OK 28.3s | OK 5.0s | · |
| `omniroute:openrouter/nvidia/nemotron-3.5-super-vl:free` | · | OK 0.9s | OK 1.7s | OK 23.9s | OK 1.4s | OK 2.8s | OK 3.8s | OK 2.7s | OK 2.6s |
| `omniroute:openrouter/google/gemma-4-31b-it:free` | · | OK 8.7s | FAIL 23.2s | FAIL 40.0s | OK 32.7s | FAIL 38.8s | OK 12.2s | FAIL 10.2s | FAIL 26.0s |
| `omniroute:openrouter/openrouter/free` | · | OK 1.9s | OK 3.0s | OK 9.8s | OK 2.9s | OK 1.5s | OK 22.5s | OK 2.2s | · |
| `omniroute:cerebras/zai-glm-4.7` | · | FAIL 0.3s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | · |
| `omniroute:cerebras/gemma-4-31b` | · | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | · |
| `omniroute:cerebras/gpt-oss-120b` | · | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | FAIL 0.0s | · |
| `omniroute:nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b` | · | OK 1.5s | OK 1.9s | OK 8.4s | OK 1.4s | OK 2.7s | OK 4.3s | OK 1.7s | OK 3.6s |

<details><summary>Motivos de fallo (34)</summary>

| objetivo | prueba | motivo |
|---|---|---|
| `omniroute:claude-go` | tools | sin tool_calls (finish=stop) |
| `omniroute:groq/openai/gpt-oss-120b` | ping | HTTP 413: [groq/openai/gpt-oss-120b] Request too large for model `openai/gpt-oss-120b` in organization `org_<REDACTED>` s (reset after 2m 49s) |
| `omniroute:groq/openai/gpt-oss-120b` | json | HTTP 413: [groq/openai/gpt-oss-120b] Request too large for model `openai/gpt-oss-120b` in organization `org_<REDACTED>` s (reset after 2m 49s) |
| `omniroute:groq/openai/gpt-oss-120b` | code | HTTP 413: [groq/openai/gpt-oss-120b] Request too large for model `openai/gpt-oss-120b` in organization `org_<REDACTED>` s (reset after 2m 49s) |
| `omniroute:groq/openai/gpt-oss-120b` | tools | HTTP 413: [groq/openai/gpt-oss-120b] Request too large for model `openai/gpt-oss-120b` in organization `org_<REDACTED>` s (reset after 2m 49s) |
| `omniroute:groq/openai/gpt-oss-120b` | longctx | HTTP 413: [groq/openai/gpt-oss-120b] Request too large for model `openai/gpt-oss-120b` in organization `org_<REDACTED>` s (reset after 2m 49s) |
| `omniroute:groq/openai/gpt-oss-120b` | spanish | HTTP 413: [groq/openai/gpt-oss-120b] Request too large for model `openai/gpt-oss-120b` in organization `org_<REDACTED>` s (reset after 2m 49s) |
| `omniroute:groq/openai/gpt-oss-120b` | stream | HTTP 413: {"error":{"message":"[groq/openai/gpt-oss-120b] Request too large for model `openai/gpt-oss-120b` in organization `org_<REDACTED>` s ( |
| `omniroute:openrouter/google/gemma-4-31b-it:free` | code | tests fallan: SyntaxError: invalid syntax |
| `omniroute:openrouter/google/gemma-4-31b-it:free` | json | HTTP 504: The operation was aborted |
| `omniroute:openrouter/google/gemma-4-31b-it:free` | stream | no llega por trozos (0 trozo(s)) |
| `omniroute:openrouter/google/gemma-4-31b-it:free` | longctx | HTTP 429: All credentials for model google/gemma-4-31b-it:free are cooling down |
| `omniroute:openrouter/google/gemma-4-31b-it:free` | vision | HTTP 504: The operation was aborted |
| `omniroute:cerebras/zai-glm-4.7` | ping | HTTP 404: [cerebras/zai-glm-4.7] [404]: upstream error (reset after 2m) |
| `omniroute:cerebras/zai-glm-4.7` | json | HTTP 404: [cerebras/zai-glm-4.7] upstream error (reset after 2m) |
| `omniroute:cerebras/zai-glm-4.7` | code | HTTP 404: [cerebras/zai-glm-4.7] upstream error (reset after 2m) |
| `omniroute:cerebras/zai-glm-4.7` | tools | HTTP 404: [cerebras/zai-glm-4.7] upstream error (reset after 2m) |
| `omniroute:cerebras/zai-glm-4.7` | longctx | HTTP 404: [cerebras/zai-glm-4.7] upstream error (reset after 2m) |
| `omniroute:cerebras/zai-glm-4.7` | spanish | HTTP 404: [cerebras/zai-glm-4.7] upstream error (reset after 2m) |
| `omniroute:cerebras/zai-glm-4.7` | stream | HTTP 404: {"error":{"message":"[cerebras/zai-glm-4.7] upstream error (reset after 2m)","retry_after":120,"reset_at":"2026-12-09T13:15:42.827Z"}} |
| `omniroute:cerebras/gemma-4-31b` | ping | HTTP 404: [cerebras/gemma-4-31b] upstream error (reset after 2m) |
| `omniroute:cerebras/gemma-4-31b` | json | HTTP 404: [cerebras/gemma-4-31b] upstream error (reset after 2m) |
| `omniroute:cerebras/gemma-4-31b` | code | HTTP 404: [cerebras/gemma-4-31b] upstream error (reset after 2m) |
| `omniroute:cerebras/gemma-4-31b` | tools | HTTP 404: [cerebras/gemma-4-31b] upstream error (reset after 2m) |
| `omniroute:cerebras/gemma-4-31b` | longctx | HTTP 404: [cerebras/gemma-4-31b] upstream error (reset after 2m) |
| `omniroute:cerebras/gemma-4-31b` | spanish | HTTP 404: [cerebras/gemma-4-31b] upstream error (reset after 2m) |
| `omniroute:cerebras/gemma-4-31b` | stream | HTTP 404: {"error":{"message":"[cerebras/gemma-4-31b] upstream error (reset after 2m)","retry_after":120,"reset_at":"2026-12-09T13:15:42.845Z"}} |
| `omniroute:cerebras/gpt-oss-120b` | ping | HTTP 404: [cerebras/gpt-oss-120b] upstream error (reset after 2m) |
| `omniroute:cerebras/gpt-oss-120b` | json | HTTP 404: [cerebras/gpt-oss-120b] upstream error (reset after 2m) |
| `omniroute:cerebras/gpt-oss-120b` | code | HTTP 404: [cerebras/gpt-oss-120b] upstream error (reset after 2m) |
| `omniroute:cerebras/gpt-oss-120b` | tools | HTTP 404: [cerebras/gpt-oss-120b] upstream error (reset after 2m) |
| `omniroute:cerebras/gpt-oss-120b` | longctx | HTTP 404: [cerebras/gpt-oss-120b] upstream error (reset after 2m) |
| `omniroute:cerebras/gpt-oss-120b` | spanish | HTTP 404: [cerebras/gpt-oss-120b] upstream error (reset after 2m) |
| `omniroute:cerebras/gpt-oss-120b` | stream | HTTP 404: {"error":{"message":"[cerebras/gpt-oss-120b] upstream error (reset after 2m)","retry_after":120,"reset_at":"2026-12-09T13:15:42.845Z"}} |

</details>

## B) NVIDIA directa

| objetivo | models | ping | json | code | tools | longctx | spanish | stream | vision | embed | genai_image | genai_asr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `nvidia:/models` | OK 0.1s | · | · | · | · | · | · | · | · | · | · | · |
| `nvidia:moonshotai/kimi-k3.1-pro` | · | FAIL 15.2s | FAIL 15.2s | FAIL 57.6s | OK 41.6s | OK 18.1s | OK 34.8s | OK 44.6s | · | · | · | · |
| `nvidia:nvidia/nemotron-3-ultra-550b-a55b` | · | OK 0.7s | OK 2.6s | OK 13.2s | OK 2.1s | OK 5.0s | OK 7.2s | OK 2.5s | · | · | · | · |
| `nvidia:nvidia/nemotron-3.5-super-vl-120b-a12b` | · | OK 3.5s | OK 1.8s | OK 4.6s | OK 1.0s | OK 2.5s | OK 3.5s | OK 1.9s | OK 2.4s | · | · | · |
| `nvidia:poolside/laguna-xs-2.1` | · | OK 0.3s | OK 1.6s | OK 2.6s | OK 2.9s | OK 1.9s | OK 2.2s | OK 1.1s | · | · | · | · |
| `nvidia:mistralai/mistral-large-4-1t-a52b` | · | OK 14.2s | FAIL 60.1s | FAIL 60.3s | FAIL 60.1s | OK 59.9s | FAIL 60.1s | OK 39.9s | · | · | · | · |
| `nvidia:nemotron-3.5-embed-8b` | OK 0.2s | · | · | · | · | · | · | · | · | OK 0.3s | · | · |
| `nvidia-genai:flux_1-schnell` | · | · | · | · | · | · | · | · | · | · | FAIL 0.1s | · |
| `nvidia-genai:qwen-image` | · | · | · | · | · | · | · | · | · | · | FAIL 0.1s | · |
| `nvidia-genai:whisper-large-v3` | · | · | · | · | · | · | · | · | · | · | · | FAIL 0.2s |
| `nvidia:minimaxai/minimax-m3.1-flash` | · | FAIL 60.1s | FAIL 60.1s | FAIL 60.1s | FAIL 60.1s | FAIL 60.2s | FAIL 60.1s | FAIL 60.1s | · | · | · | · |

<details><summary>Motivos de fallo (17)</summary>

| objetivo | prueba | motivo |
|---|---|---|
| `nvidia:moonshotai/kimi-k3.1-pro` | ping | HTTP 503: router policy class "default" queue max_wait_ms limit reached (current=15000, limit=15000) |
| `nvidia:moonshotai/kimi-k3.1-pro` | json | HTTP 503: router policy class "default" queue max_wait_ms limit reached (current=15001, limit=15000) |
| `nvidia:moonshotai/kimi-k3.1-pro` | code | content vacio (finish=stop, solo reasoning) |
| `nvidia:mistralai/mistral-large-4-1t-a52b` | spanish | timeout/conexion: TimeoutError('The read operation timed out') |
| `nvidia:mistralai/mistral-large-4-1t-a52b` | json | timeout/conexion: TimeoutError('The read operation timed out') |
| `nvidia:mistralai/mistral-large-4-1t-a52b` | code | timeout/conexion: TimeoutError('The read operation timed out') |
| `nvidia:mistralai/mistral-large-4-1t-a52b` | tools | timeout/conexion: TimeoutError('The read operation timed out') |
| `nvidia-genai:flux_1-schnell` | genai_image | ningun endpoint funciona; ultimo: HTTP 404: 404 page not found  |
| `nvidia-genai:qwen-image` | genai_image | ningun endpoint funciona; ultimo: HTTP 404: 404 page not found  |
| `nvidia-genai:whisper-large-v3` | genai_asr | ningun endpoint HTTP funciona; ultimo: HTTP 404: 404 page not found  |
| `nvidia:minimaxai/minimax-m3.1-flash` | ping | timeout/conexion: TimeoutError('The read operation timed out') |
| `nvidia:minimaxai/minimax-m3.1-flash` | json | timeout/conexion: TimeoutError('The read operation timed out') |
| `nvidia:minimaxai/minimax-m3.1-flash` | code | timeout/conexion: TimeoutError('The read operation timed out') |
| `nvidia:minimaxai/minimax-m3.1-flash` | tools | timeout/conexion: TimeoutError('The read operation timed out') |
| `nvidia:minimaxai/minimax-m3.1-flash` | longctx | timeout/conexion: TimeoutError('The read operation timed out') |
| `nvidia:minimaxai/minimax-m3.1-flash` | spanish | timeout/conexion: TimeoutError('The read operation timed out') |
| `nvidia:minimaxai/minimax-m3.1-flash` | stream | timeout/conexion: TimeoutError('The read operation timed out') |

</details>

## C) OpenCode (agente real)

| objetivo | ping_opencode | agent |
|---|---|---|
| `opencode:opencode/longcat-2.5-free` | FAIL 5.0s | FAIL 4.8s |
| `opencode:opencode/glm-5.3-flash-free` | FAIL 4.1s | FAIL 4.5s |
| `opencode:openrouter/openrouter/free` | OK 9.7s | OK 42.0s |
| `opencode:opencode/hy4-flash-free` | OK 15.5s | OK 29.9s |
| `opencode:opencode/deepseek-v4.1-flash-free` | OK 12.9s | OK 21.4s |
| `opencode:opencode/nemotron-3.5-lightning-free` | OK 9.7s | OK 18.6s |
| `opencode:nvidia/moonshotai/kimi-k3.1-pro` | OK 51.9s | OK 199.2s |

<details><summary>Motivos de fallo (4)</summary>

| objetivo | prueba | motivo |
|---|---|---|
| `opencode:opencode/longcat-2.5-free` | ping_opencode | rc=1: Error: { "name": "UnknownError", "data": { "message": "Unexpected server error. Check server logs for details.", "ref": "err_7108eeaa" } } |
| `opencode:opencode/longcat-2.5-free` | agent | no creo fizzbuzz.py (rc=1): Error: { "name": "UnknownError", "data": { "message": "Unexpected server error. Check server logs for details.", "ref": "err_a8ae23f |
| `opencode:opencode/glm-5.3-flash-free` | ping_opencode | rc=1: Error: { "name": "UnknownError", "data": { "message": "Unexpected server error. Check server logs for details.", "ref": "err_1d5683f8" } } |
| `opencode:opencode/glm-5.3-flash-free` | agent | no creo fizzbuzz.py (rc=1): Error: { "name": "UnknownError", "data": { "message": "Unexpected server error. Check server logs for details.", "ref": "err_7e2e7a6 |

</details>

## D) Claves directas de proveedores (desde un servidor propio)

| objetivo | models | ping | json | code | tools | longctx | spanish | stream | vision |
|---|---|---|---|---|---|---|---|---|---|
| `srv-groq:models` | OK 0.3s | · | · | · | · | · | · | · | · |
| `srv-groq:openai/gpt-oss-120b` | · | OK 0.4s | OK 0.7s | OK 1.4s | OK 0.5s | FAIL 0.2s | OK 0.9s | OK 0.7s | · |
| `srv-groq:llama-3.3-70b-versatile` | · | FAIL 0.2s | FAIL 0.1s | FAIL 0.1s | FAIL 0.1s | FAIL 0.3s | FAIL 0.1s | FAIL 0.1s | · |
| `srv-cerebras:models` | OK 0.2s | · | · | · | · | · | · | · | · |
| `srv-cerebras:gpt-oss-120b` | · | FAIL 0.2s | FAIL 0.2s | FAIL 0.2s | FAIL 0.2s | FAIL 0.3s | FAIL 0.2s | FAIL 0.3s | · |
| `srv-cerebras:zai-glm-4.7` | · | FAIL 0.2s | FAIL 0.2s | FAIL 0.2s | FAIL 0.2s | FAIL 0.3s | FAIL 0.2s | FAIL 0.2s | · |
| `srv-cerebras:qwen-3.8-27b` | · | FAIL 0.2s | FAIL 0.2s | FAIL 0.2s | FAIL 0.2s | FAIL 0.4s | FAIL 0.2s | FAIL 0.2s | · |
| `srv-mistral:models` | OK 0.2s | · | · | · | · | · | · | · | · |
| `srv-mistral:mistral-small-latest` | · | FAIL 0.2s | FAIL 0.8s | FAIL 0.2s | FAIL 0.2s | FAIL 0.3s | FAIL 0.2s | FAIL 0.2s | · |
| `srv-mistral:mistral-medium-latest` | · | FAIL 0.2s | FAIL 0.2s | FAIL 0.2s | FAIL 0.2s | FAIL 0.3s | FAIL 0.3s | FAIL 0.2s | · |
| `srv-gemini:models` | OK 0.2s | · | · | · | · | · | · | · | · |
| `srv-gemini:gemini-2.5-flash` | · | OK 0.5s | OK 1.9s | OK 1.6s | OK 1.0s | OK 1.6s | OK 0.9s | OK 1.5s | OK 1.7s |
| `srv-gemini:gemma-4-31b-it` | · | FAIL 16.5s | OK 13.8s | FAIL 21.8s | OK 26.5s | FAIL 0.2s | OK 18.9s | OK 50.7s | OK 19.5s |
| `srv-deepinfra:models` | OK 1.0s | · | · | · | · | · | · | · | · |
| `srv-deepinfra:deepseek-ai/DeepSeek-V4-Flash` | · | FAIL 0.6s | FAIL 0.6s | FAIL 0.6s | FAIL 0.5s | FAIL 1.0s | FAIL 0.5s | FAIL 0.5s | · |
| `srv-deepinfra:openai/gpt-oss-20b` | · | FAIL 0.5s | FAIL 0.5s | FAIL 0.5s | FAIL 0.5s | FAIL 1.1s | FAIL 0.6s | FAIL 0.5s | · |
| `srv-deepinfra:nvidia/NVIDIA-Nemotron-3.5-Super-VL` | · | FAIL 0.6s | FAIL 0.5s | FAIL 0.5s | FAIL 0.6s | FAIL 1.0s | FAIL 0.5s | FAIL 0.6s | FAIL 0.7s |
| `srv-featherless:models` | OK 0.5s | · | · | · | · | · | · | · | · |
| `srv-featherless:openai/gpt-oss-120b` | · | FAIL 0.9s | FAIL 0.8s | FAIL 0.8s | FAIL 0.8s | FAIL 0.7s | FAIL 0.5s | FAIL 0.5s | · |
| `srv-featherless:zai-org/GLM-5.3-Flash` | · | FAIL 0.5s | FAIL 0.5s | FAIL 0.5s | FAIL 0.5s | FAIL 0.7s | FAIL 0.4s | FAIL 0.5s | · |
| `srv-chutes:models` | OK 0.2s | · | · | · | · | · | · | · | · |
| `srv-chutes:deepseek-ai/DeepSeek-V4.1-Flash-1017` | · | FAIL 0.6s | FAIL 0.2s | FAIL 0.4s | FAIL 0.4s | FAIL 0.4s | FAIL 0.2s | FAIL 0.3s | · |
| `srv-chutes:google/gemma-4-26B-A4B-it-TEE` | · | FAIL 0.3s | FAIL 0.3s | FAIL 0.4s | FAIL 0.4s | FAIL 0.6s | FAIL 0.2s | FAIL 0.6s | FAIL 0.2s |

<details><summary>Motivos de fallo (97)</summary>

| objetivo | prueba | motivo |
|---|---|---|
| `srv-groq:openai/gpt-oss-120b` | longctx | HTTP 413: Request too large for model `openai/gpt-oss-120b` in organization `org_<REDACTED>` service tier `on_demand` on tokens per minute (TPM) |
| `srv-groq:llama-3.3-70b-versatile` | spanish | HTTP 404: The model `llama-3.3-70b-versatile` does not exist or you do not have access to it. |
| `srv-groq:llama-3.3-70b-versatile` | stream | HTTP 404: {"error":{"message":"The model `llama-3.3-70b-versatile` does not exist or you do not have access to it.","type":"invalid_request_error","code":"model |
| `srv-groq:llama-3.3-70b-versatile` | json | HTTP 404: The model `llama-3.3-70b-versatile` does not exist or you do not have access to it. |
| `srv-groq:llama-3.3-70b-versatile` | tools | HTTP 404: The model `llama-3.3-70b-versatile` does not exist or you do not have access to it. |
| `srv-groq:llama-3.3-70b-versatile` | ping | HTTP 404: The model `llama-3.3-70b-versatile` does not exist or you do not have access to it. |
| `srv-groq:llama-3.3-70b-versatile` | code | HTTP 404: The model `llama-3.3-70b-versatile` does not exist or you do not have access to it. |
| `srv-groq:llama-3.3-70b-versatile` | longctx | HTTP 404: The model `llama-3.3-70b-versatile` does not exist or you do not have access to it. |
| `srv-cerebras:gpt-oss-120b` | ping | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:gpt-oss-120b` | json | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:gpt-oss-120b` | code | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:gpt-oss-120b` | tools | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:gpt-oss-120b` | longctx | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:gpt-oss-120b` | stream | HTTP 402: {"message":"Payment required to access this resource. Visit your billing tab.","type":"payment_required_error","param":"quota","code":"payment_require |
| `srv-cerebras:gpt-oss-120b` | spanish | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:zai-glm-4.7` | json | HTTP 404: Model zai-glm-4.7 is archived and unavailable for the organization. |
| `srv-cerebras:zai-glm-4.7` | spanish | HTTP 404: Model zai-glm-4.7 is archived and unavailable for the organization. |
| `srv-cerebras:zai-glm-4.7` | longctx | HTTP 404: Model zai-glm-4.7 is archived and unavailable for the organization. |
| `srv-cerebras:zai-glm-4.7` | stream | HTTP 404: {"message":"Model zai-glm-4.7 is archived and unavailable for the organization.","type":"model_archived_error","param":"model","code":"model_archived" |
| `srv-cerebras:zai-glm-4.7` | tools | HTTP 404: Model zai-glm-4.7 is archived and unavailable for the organization. |
| `srv-cerebras:zai-glm-4.7` | ping | HTTP 404: Model zai-glm-4.7 is archived and unavailable for the organization. |
| `srv-cerebras:zai-glm-4.7` | code | HTTP 404: Model zai-glm-4.7 is archived and unavailable for the organization. |
| `srv-cerebras:qwen-3.8-27b` | ping | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:qwen-3.8-27b` | code | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:qwen-3.8-27b` | tools | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:qwen-3.8-27b` | spanish | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:qwen-3.8-27b` | stream | HTTP 402: {"message":"Payment required to access this resource. Visit your billing tab.","type":"payment_required_error","param":"quota","code":"payment_require |
| `srv-cerebras:qwen-3.8-27b` | json | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-cerebras:qwen-3.8-27b` | longctx | HTTP 402: Payment required to access this resource. Visit your billing tab. |
| `srv-mistral:mistral-small-latest` | ping | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-small-latest` | stream | HTTP 402: {"object":"error","message":"You need a subscription to access this API.","type":"billing_no_api_budget_configured","param":null,"code":"2314","raw_st |
| `srv-mistral:mistral-small-latest` | tools | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-small-latest` | code | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-small-latest` | json | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-small-latest` | longctx | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-small-latest` | spanish | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-medium-latest` | json | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-medium-latest` | tools | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-medium-latest` | longctx | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-medium-latest` | ping | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-medium-latest` | code | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-medium-latest` | spanish | HTTP 402: You need a subscription to access this API. |
| `srv-mistral:mistral-medium-latest` | stream | HTTP 402: {"object":"error","message":"You need a subscription to access this API.","type":"billing_no_api_budget_configured","param":null,"code":"2314","raw_st |
| `srv-gemini:gemma-4-31b-it` | ping | no responde 'ok': '<thought>*   Input: "Responde solo con la palabra: ok" (Resp' |
| `srv-gemini:gemma-4-31b-it` | code | tests fallan: IndentationError: unexpected indent |
| `srv-gemini:gemma-4-31b-it` | longctx | HTTP 429: [{ "error": { "code": 429, "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error |
| `srv-deepinfra:deepseek-ai/DeepSeek-V4-Flash` | ping | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:deepseek-ai/DeepSeek-V4-Flash` | json | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:deepseek-ai/DeepSeek-V4-Flash` | code | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:deepseek-ai/DeepSeek-V4-Flash` | tools | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:deepseek-ai/DeepSeek-V4-Flash` | spanish | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:deepseek-ai/DeepSeek-V4-Flash` | longctx | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:deepseek-ai/DeepSeek-V4-Flash` | stream | HTTP 402: {"error":{"message":"You need positive balance to do inference. Please add balance manually or setup top-up","type":"invalid_request_error","param":nu |
| `srv-deepinfra:openai/gpt-oss-20b` | json | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:openai/gpt-oss-20b` | code | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:openai/gpt-oss-20b` | tools | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:openai/gpt-oss-20b` | longctx | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:openai/gpt-oss-20b` | spanish | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:openai/gpt-oss-20b` | stream | HTTP 402: {"error":{"message":"You need positive balance to do inference. Please add balance manually or setup top-up","type":"invalid_request_error","param":nu |
| `srv-deepinfra:openai/gpt-oss-20b` | ping | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:nvidia/NVIDIA-Nemotron-3.5-Super-VL` | ping | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:nvidia/NVIDIA-Nemotron-3.5-Super-VL` | json | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:nvidia/NVIDIA-Nemotron-3.5-Super-VL` | code | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:nvidia/NVIDIA-Nemotron-3.5-Super-VL` | tools | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:nvidia/NVIDIA-Nemotron-3.5-Super-VL` | spanish | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:nvidia/NVIDIA-Nemotron-3.5-Super-VL` | longctx | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-deepinfra:nvidia/NVIDIA-Nemotron-3.5-Super-VL` | stream | HTTP 402: {"error":{"message":"You need positive balance to do inference. Please add balance manually or setup top-up","type":"invalid_request_error","param":nu |
| `srv-deepinfra:nvidia/NVIDIA-Nemotron-3.5-Super-VL` | vision | HTTP 402: You need positive balance to do inference. Please add balance manually or setup top-up |
| `srv-featherless:openai/gpt-oss-120b` | ping | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:openai/gpt-oss-120b` | code | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:openai/gpt-oss-120b` | tools | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:openai/gpt-oss-120b` | longctx | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:openai/gpt-oss-120b` | stream | HTTP 402: {"error":{"message":"Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue.","type":"invalid_request_error","param":null |
| `srv-featherless:openai/gpt-oss-120b` | json | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:openai/gpt-oss-120b` | spanish | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:zai-org/GLM-5.3-Flash` | ping | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:zai-org/GLM-5.3-Flash` | json | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:zai-org/GLM-5.3-Flash` | code | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:zai-org/GLM-5.3-Flash` | spanish | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:zai-org/GLM-5.3-Flash` | stream | HTTP 402: {"error":{"message":"Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue.","type":"invalid_request_error","param":null |
| `srv-featherless:zai-org/GLM-5.3-Flash` | tools | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-featherless:zai-org/GLM-5.3-Flash` | longctx | HTTP 402: Insufficient credits. Available balance is 0.000000000 USD. Add credits to continue. |
| `srv-chutes:deepseek-ai/DeepSeek-V4.1-Flash-1017` | json | HTTP 402: A positive balance is required for external provider execution. |
| `srv-chutes:deepseek-ai/DeepSeek-V4.1-Flash-1017` | code | HTTP 402: A positive balance is required for external provider execution. |
| `srv-chutes:deepseek-ai/DeepSeek-V4.1-Flash-1017` | tools | HTTP 402: A positive balance is required for external provider execution. |
| `srv-chutes:deepseek-ai/DeepSeek-V4.1-Flash-1017` | spanish | HTTP 402: A positive balance is required for external provider execution. |
| `srv-chutes:deepseek-ai/DeepSeek-V4.1-Flash-1017` | stream | HTTP 402: {"detail":"A positive balance is required for external provider execution."} |
| `srv-chutes:deepseek-ai/DeepSeek-V4.1-Flash-1017` | longctx | HTTP 402: A positive balance is required for external provider execution. |
| `srv-chutes:deepseek-ai/DeepSeek-V4.1-Flash-1017` | ping | HTTP 402: A positive balance is required for external provider execution. |
| `srv-chutes:google/gemma-4-26B-A4B-it-TEE` | ping | HTTP 402: Quota exceeded and account balance is $0.0, please pay with fiat or send tao to 5FpwraYTG2XqmA1LCT9UQJ688TZ1PHJfdmukz8n2cUZdkV6Q |
| `srv-chutes:google/gemma-4-26B-A4B-it-TEE` | json | HTTP 402: Quota exceeded and account balance is $0.0, please pay with fiat or send tao to 5FpwraYTG2XqmA1LCT9UQJ688TZ1PHJfdmukz8n2cUZdkV6Q |
| `srv-chutes:google/gemma-4-26B-A4B-it-TEE` | tools | HTTP 402: Quota exceeded and account balance is $0.0, please pay with fiat or send tao to 5FpwraYTG2XqmA1LCT9UQJ688TZ1PHJfdmukz8n2cUZdkV6Q |
| `srv-chutes:google/gemma-4-26B-A4B-it-TEE` | spanish | HTTP 402: Quota exceeded and account balance is $0.0, please pay with fiat or send tao to 5FpwraYTG2XqmA1LCT9UQJ688TZ1PHJfdmukz8n2cUZdkV6Q |
| `srv-chutes:google/gemma-4-26B-A4B-it-TEE` | longctx | HTTP 402: Quota exceeded and account balance is $0.0, please pay with fiat or send tao to 5FpwraYTG2XqmA1LCT9UQJ688TZ1PHJfdmukz8n2cUZdkV6Q |
| `srv-chutes:google/gemma-4-26B-A4B-it-TEE` | stream | HTTP 402: {"detail":{"message":"Quota exceeded and account balance is $0.0, please pay with fiat or send tao to 5FpwraYTG2XqmA1LCT9UQJ688TZ1PHJfdmukz8n2cUZdkV6Q |
| `srv-chutes:google/gemma-4-26B-A4B-it-TEE` | code | HTTP 402: Quota exceeded and account balance is $0.0, please pay with fiat or send tao to 5FpwraYTG2XqmA1LCT9UQJ688TZ1PHJfdmukz8n2cUZdkV6Q |
| `srv-chutes:google/gemma-4-26B-A4B-it-TEE` | vision | HTTP 402: Quota exceeded and account balance is $0.0, please pay with fiat or send tao to 5FpwraYTG2XqmA1LCT9UQJ688TZ1PHJfdmukz8n2cUZdkV6Q |

</details>

## Resumen usar / no usar

| modelo | pruebas OK de N | latencia mediana (OK) | veredicto |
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

## Notas

- `/models` responde 200 en varias claves probadas: **200 en /models no implica que el chat funcione**.
- Varios proveedores devuelven 402 (sin saldo o sin suscripcion API) o 404 (modelo archivado): se registran como FAIL con su motivo.
- Errores de cola o 503 del router se reintentan una vez; los que persisten quedan como FAIL.
- OpenCode: algunos modelos gratuitos no figuran en `opencode models` y fallan con error de servidor.
- Limitaciones: los modelos de cada proveedor son una muestra del catalogo, no el catalogo completo. Los resultados son una foto de un dia concreto.

