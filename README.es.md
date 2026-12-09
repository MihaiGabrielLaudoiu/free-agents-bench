# free-agents-bench

[English](README.md) | Español

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Dependencias](https://img.shields.io/badge/dependencias-solo%20stdlib-brightgreen)
![Licencia](https://img.shields.io/badge/licencia-AGPL--3.0-blue)

**free-agents-bench** lanza la misma batería de pruebas pequeñas y objetivas contra modelos y agentes de capa gratuita, y genera un informe que dice cuáles sirven para trabajo real y cuáles no.

## Por qué

Los catálogos de modelos gratuitos cambian cada semana. Las fichas prometen 128k de contexto, llamadas a herramientas y visión; la API a menudo responde `200` en `/models` y luego falla en la primera llamada de chat. Este banco mide lo que de verdad pasa: latencia, JSON válido, código que funciona, llamadas a herramientas, contexto largo, español, streaming y visión, una llamada cada vez con los mismos prompts.

## Arquitectura

```mermaid
flowchart LR
    CAT[catálogo targets.py] --> CORE[core.py pruebas HTTP, solo stdlib]
    CAT --> AG[agent.py pruebas de agente OpenCode]
    CORE --> LOCAL[gateway local, compatible con OpenAI]
    CORE --> REMOTE[APIs de proveedores]
    CORE -. ssh + stdin .-> SRV[tu servidor, las claves se quedan ahí]
    AG --> SAND[directorio temporal: el código generado se ejecuta con unittest]
    CORE --> RAW[results.json en bruto, no se publica]
    AG --> RAW
    RAW --> REP[report.py]
    REP --> DOC[docs/RESULTS.md]
```

- `core.py` es autocontenido (solo stdlib) para poder enviarlo por SSH a un servidor que tenga las claves. Las claves se leen de un fichero de entorno en ese host y nunca se imprimen.
- Como máximo 2 peticiones simultáneas por proveedor, timeout de 60 s y un reintento ante 429/5xx.
- Las pruebas de agente (`agent.py`) dejan que OpenCode escriba código en un directorio temporal y luego ejecutan `unittest discover` sobre él. Pasar significa que el código generado funciona, no solo que el modelo contestó.
- Los motivos de fallo se guardan por celda y se redactan antes de publicar (URLs, IPs e IDs de cuenta).

## Qué mide cada prueba

| Prueba | Comprueba |
|---|---|
| `models` | el proveedor lista modelos (no prueba que el chat funcione) |
| `ping` | una completion de chat mínima funciona |
| `json` | la respuesta es solo un objeto JSON con las claves pedidas |
| `code` | una función `merge_intervals` generada pasa sus tests unitarios |
| `tools` | el modelo emite una entrada real de `tool_calls` |
| `longctx` | el modelo encuentra un dato escondido en un contexto de ~100k caracteres |
| `spanish` | una explicación corta en español, no en inglés |
| `stream` | la respuesta en streaming llega por trozos y termina bien |
| `vision` | el modelo lee el número de una imagen de prueba sintética |
| `embed`, `genai_image`, `genai_asr` | endpoints de embeddings, generación de imagen y voz a texto |
| `ping_opencode`, `agent` | OpenCode completa una tarea puntual de extremo a extremo |

## Uso

```sh
export OMNIROUTE_URL=http://localhost:4000/v1   # tu gateway local compatible con OpenAI
export NVIDIA_API_KEY=...                       # solo para las pruebas directas de NVIDIA
python3 bench.py --phase local                  # gateway local + NVIDIA directa
python3 bench.py --phase agents --only opencode # pruebas de agente OpenCode
BENCH_SSH_HOST=usuario@tu-servidor BENCH_ENVFILE='~/keys.env' python3 bench.py --phase server
python3 bench.py --only groq                    # filtra objetivos por nombre
```

Los resultados se guardan en `results.json` (ignorado por git) y se renderizan en `docs/RESULTS.md`.

## Resultados

Foto del 2026-12-10 (timeout 60 s, como máximo 2 peticiones simultáneas por proveedor). Regla del veredicto: `USAR` cuando pasa al menos el 85 % de las pruebas puntuadas, `USAR CON CAUTELA` desde el 50 %, y `NO USAR` por debajo o si falla el primer ping. Las tablas completas por prueba y los motivos de fallo están en [docs/RESULTS.md](docs/RESULTS.md).

| Modelo | Pruebas OK | Latencia mediana (OK) | Veredicto |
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


Cómo leer la tabla: un modelo con `NO USAR` y muchos errores 402 o 404 suele ser un problema de facturación o de catálogo en ese proveedor, no de capacidad. Las latencias son de una máquina, en un día.

## Decisiones de configuración

- **Solo stdlib.** Sin `requests` ni SDKs. El mismo fichero corre en local y en un servidor.
- **Las claves nunca van al repo ni a la salida.** Se leen de variables de entorno o de un fichero de entorno en el host que llama a las APIs, y se redactan de los motivos de fallo.
- **Educado con los proveedores.** Límite de concurrencia por proveedor y un reintento ante 429/5xx.
- **Veredictos honestos.** Un modelo que responde en `/models` pero falla en el chat se reporta como fallo.

## Qué no se incluye

- El `results.json` en bruto (contiene salidas completas de modelos desde mis cuentas).
- Pruebas contra bots privados y contenedores de agentes autoalojados. Son específicos de mi infraestructura y no forman parte de este banco público.
- Nombres de cuenta, IDs de organización, endpoints de mis servicios propios y claves de API.

## Licencia

[AGPL-3.0](LICENSE).
