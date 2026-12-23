"""Optional LLM gate. The model can only VETO an entry the rules already proposed. It never creates, sizes or exits a trade.
Works with any OpenAI-compatible local server (llama.cpp server, Ollama /v1, vLLM, LM Studio): set base_url and model.
Only closed-bar information is placed in the prompt. Every call is logged with latency. On error the policy is configurable:
fail_mode 'allow' (default for paper research, the gated account then equals the base account for that trade) or 'veto'."""
import json, time, urllib.request


class LLMGate:
    def __init__(self, base_url="http://127.0.0.1:8080/v1", model="local", timeout=5.0, fail_mode="allow", api_key=None):
        self.base, self.model, self.timeout, self.fail_mode, self.key = base_url.rstrip("/"), model, timeout, fail_mode, api_key

    @staticmethod
    def build_prompt(ctx):
        return ("You review a proposed paper trade from a rules engine. You may only answer with JSON "
                '{"action":"allow"|"veto","reason":"short"}. Veto only if the context shows a concrete reason; default is allow.\n'
                f"Context (closed bars only): {json.dumps(ctx)}")

    def review(self, ctx):
        t0 = time.time()
        try:
            body = {"model": self.model, "temperature": 0, "max_tokens": 80,
                    "messages": [{"role": "user", "content": self.build_prompt(ctx)}]}
            req = urllib.request.Request(self.base + "/chat/completions", json.dumps(body).encode(),
                                         {"Content-Type": "application/json", **({"Authorization": f"Bearer {self.key}"} if self.key else {})})
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                text = json.load(r)["choices"][0]["message"]["content"]
            d = json.loads(text[text.index("{"): text.rindex("}") + 1])
            action = d.get("action")
            if action not in ("allow", "veto"):
                raise ValueError(f"bad action {action!r}")
            return {"action": action, "reason": str(d.get("reason", ""))[:200], "latency_ms": int((time.time() - t0) * 1000), "error": None}
        except Exception as e:
            return {"action": self.fail_mode, "reason": "llm_error", "latency_ms": int((time.time() - t0) * 1000), "error": str(e)[:200]}
