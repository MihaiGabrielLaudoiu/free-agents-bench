"""Catalogo de objetivos. Los modelos que no existan fallaran y quedaran registrados como FAIL."""
import os

BASIC = ["ping", "json", "code", "tools", "longctx", "spanish", "stream"]
VIS = BASIC + ["vision"]

OMNI = os.environ.get("OMNIROUTE_URL", "http://localhost:4000/v1")  # tu gateway local
NV = "https://integrate.api.nvidia.com/v1"
NVKEY = {"env": "NVIDIA_API_KEY"}
ENVF = os.environ.get("BENCH_ENVFILE", "~/.config/free-agents-bench/keys.env")  # claves en el servidor, nunca en el repo


def _t(group, provider, name, base, model, tests, key=None):
    return {"group": group, "provider": provider, "name": name, "base": base, "model": model, "tests": tests, "key": key}


def omniroute():
    ms = [("claude-go", "omniroute-combo", BASIC), ("mega-free", "omniroute-combo", BASIC),
          ("groq/openai/gpt-oss-120b", "groq", BASIC), ("gemini/gemini-2.5-flash", "gemini", VIS),
          ("openrouter/nvidia/nemotron-3-ultra-550b-a55b:free", "openrouter", BASIC),
          ("openrouter/nvidia/nemotron-3.5-super-vl:free", "openrouter", VIS),
          ("openrouter/google/gemma-4-31b-it:free", "openrouter", VIS),
          ("openrouter/openrouter/free", "openrouter", BASIC),
          ("cerebras/zai-glm-4.7", "cerebras", BASIC), ("cerebras/gemma-4-31b", "cerebras", BASIC),
          ("cerebras/gpt-oss-120b", "cerebras", BASIC),
          ("nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b", "nvidia", VIS)]
    return [_t("omniroute", "omniroute-catalog", "omniroute:/models", OMNI, "(models)", ["models"])] + \
        [_t("omniroute", p, "omniroute:" + m, OMNI, m, tests) for m, p, tests in ms]


def nvidia():
    ms = [("moonshotai/kimi-k3.1-pro", BASIC), ("nvidia/nemotron-3-ultra-550b-a55b", BASIC),
          ("nvidia/nemotron-3.5-super-vl-120b-a12b", VIS), ("poolside/laguna-xs-2.1", BASIC),
          ("mistralai/mistral-large-4-1t-a52b", BASIC), ("minimaxai/minimax-m3.1-flash", BASIC)]
    out = [_t("nvidia", "nvidia", "nvidia:/models", NV, "(models)", ["models"], NVKEY)]
    out += [_t("nvidia", "nvidia", "nvidia:" + m, NV, m, tests, NVKEY) for m, tests in ms]
    out.append(_t("nvidia", "nvidia", "nvidia:nemotron-3.5-embed-8b", NV, "nvidia/nemotron-3.5-embed-8b", ["models", "embed"], NVKEY))
    gen = "https://ai.api.nvidia.com/v1/genai/"
    img = {"prompt": "un gato rojo sentado en una ventana", "width": 1024, "height": 1024, "seed": 0, "steps": 4}
    t = _t("nvidia", "nvidia-genai", "nvidia-genai:flux_1-schnell", gen, "black-forest-labs/flux.1-schnell", ["genai_image"], NVKEY)
    t["candidates"] = [(gen + "black-forest-labs/flux.1-schnell", img), (gen + "black-forest-labs/flux_1-schnell", img),
                       (NV + "/images/generations", {"model": "black-forest-labs/flux.1-schnell", "prompt": img["prompt"]})]
    out.append(t)
    t = _t("nvidia", "nvidia-genai", "nvidia-genai:qwen-image", gen, "qwen/qwen-image", ["genai_image"], NVKEY)
    q = {"prompt": img["prompt"], "width": 1024, "height": 1024, "seed": 0}
    t["candidates"] = [(gen + "qwen/qwen-image", q), (gen + "qwen/qwen_image", q), (NV + "/images/generations", {"model": "qwen/qwen-image", "prompt": img["prompt"]})]
    out.append(t)
    t = _t("nvidia", "nvidia-genai", "nvidia-genai:whisper-large-v3", NV, "openai/whisper-large-v3", ["genai_asr"], NVKEY)
    t["candidates"] = [(NV + "/audio/transcriptions", "openai/whisper-large-v3"), (NV + "/audio/transcriptions", "whisper-large-v3"),
                       ("https://ai.api.nvidia.com/v1/audio/transcriptions", "openai/whisper-large-v3")]
    out.append(t)
    return out


def server():
    """Claves directas del servidor; se ejecutan alli dentro de ssh."""
    def k(*v):
        return {"envfile": ENVF, "vars": list(v)}
    P = [("groq", "https://api.groq.com/openai/v1", k("groq", "GROQ_API_KEY"),
          [("openai/gpt-oss-120b", BASIC), ("llama-3.3-70b-versatile", BASIC)]),
         ("cerebras", "https://api.cerebras.ai/v1", k("cerebras"),
          [("gpt-oss-120b", BASIC), ("zai-glm-4.7", BASIC), ("qwen-3.8-27b", BASIC)]),
         ("mistral", "https://api.mistral.ai/v1", k("mistral"),
          [("mistral-small-latest", BASIC), ("mistral-medium-latest", BASIC)]),
         ("gemini", "https://generativelanguage.googleapis.com/v1beta/openai", k("GEMINI_API_KEY", "GOOGLE_API_KEY", "googleaistudio"),
          [("gemini-2.5-flash", VIS), ("gemma-4-31b-it", VIS)]),
         ("deepinfra", "https://api.deepinfra.com/v1/openai", k("deepinfra"),
          [("deepseek-ai/DeepSeek-V4-Flash", BASIC), ("openai/gpt-oss-20b", BASIC), ("nvidia/NVIDIA-Nemotron-3.5-Super-VL", VIS)]),
         ("featherless", "https://api.featherless.ai/v1", k("featherless"),
          [("openai/gpt-oss-120b", BASIC), ("zai-org/GLM-5.3-Flash", BASIC)]),
         ("chutes", "https://llm.chutes.ai/v1", k("chutes"),
          [("deepseek-ai/DeepSeek-V4.1-Flash-1017", BASIC), ("google/gemma-4-26B-A4B-it-TEE", VIS)])]
    out = []
    for prov, base, key, ms in P:
        out.append(_t("server", "srv-" + prov, "srv-%s:models" % prov, base, "(models)", ["models"], key))
        for m, tests in ms:
            out.append(_t("server", "srv-" + prov, "srv-%s:%s" % (prov, m), base, m, tests, key))
    return out


# modelos OpenCode: (modelo, pruebas con opencode)
OPENCODE = ["opencode/longcat-2.5-free", "opencode/hy4-flash-free", "opencode/glm-5.3-flash-free",
            "opencode/deepseek-v4.1-flash-free", "opencode/nemotron-3.5-lightning-free",
            "nvidia/moonshotai/kimi-k3.1-pro", "openrouter/openrouter/free"]
