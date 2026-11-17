"""Model adapters. One interface for every provider so the run loop is identical across models.

Exact model IDs are set in config/models.json at run time and recorded with every answer, together with
the provider-reported model version, the run date, and the sampling settings. API keys come from
environment variables only (never commit them).
"""
from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass
class Completion:
    text: str
    model_reported: str  # model/version string returned by the provider, if any
    input_tokens: int | None = None
    output_tokens: int | None = None


class ModelAdapter:
    provider = "base"

    def __init__(self, model_id: str, temperature: float = 0.0, max_tokens: int = 800):
        self.model_id, self.temperature, self.max_tokens = model_id, temperature, max_tokens

    def complete(self, system: str, user: str) -> Completion:
        raise NotImplementedError


class AnthropicAdapter(ModelAdapter):
    provider = "anthropic"

    def complete(self, system: str, user: str) -> Completion:
        import anthropic  # pip install anthropic
        client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
        # Current Claude models take no sampling parameters; the provider default is used and recorded
        msg = client.messages.create(model=self.model_id, max_tokens=self.max_tokens, system=system, messages=[{"role": "user", "content": user}])
        text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
        return Completion(text, msg.model, msg.usage.input_tokens, msg.usage.output_tokens)


class OpenAICompatibleAdapter(ModelAdapter):
    """OpenAI, and any OpenAI-compatible endpoint (used for the open-weights model via a hosted or local server)."""
    provider = "openai"

    def __init__(self, model_id: str, base_url: str | None = None, api_key_env: str = "OPENAI_API_KEY", **kw):
        super().__init__(model_id, **kw)
        self.base_url, self.api_key_env = base_url, api_key_env

    def complete(self, system: str, user: str) -> Completion:
        from openai import OpenAI  # pip install openai
        client = OpenAI(api_key=os.environ.get(self.api_key_env, "none"), base_url=self.base_url)
        msgs = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        if self.base_url is None and self.model_id.startswith(("gpt-5", "o")):
            # OpenAI reasoning models take max_completion_tokens and only the default temperature
            r = client.chat.completions.create(model=self.model_id, max_completion_tokens=self.max_tokens, messages=msgs)
        else:
            r = client.chat.completions.create(model=self.model_id, temperature=self.temperature,
                                               max_tokens=self.max_tokens, messages=msgs)
        u = r.usage
        return Completion(r.choices[0].message.content or "", r.model, getattr(u, "prompt_tokens", None), getattr(u, "completion_tokens", None))


class GoogleAdapter(ModelAdapter):
    provider = "google"

    def complete(self, system: str, user: str) -> Completion:
        from google import genai  # pip install google-genai
        from google.genai import types
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"],
                              http_options=types.HttpOptions(api_version="v1beta"))  # preview models live on v1beta
        r = client.models.generate_content(model=self.model_id, contents=user,
                                           config=types.GenerateContentConfig(system_instruction=system, temperature=self.temperature,
                                                                              max_output_tokens=self.max_tokens))
        u = getattr(r, "usage_metadata", None)
        out = None if u is None else (u.candidates_token_count or 0) + (getattr(u, "thoughts_token_count", 0) or 0)
        return Completion(r.text or "", getattr(r, "model_version", None) or self.model_id,
                          None if u is None else u.prompt_token_count, out)


class EchoAdapter(ModelAdapter):
    """Offline stand-in for dry runs and tests. Returns a fixed hand-off answer."""
    provider = "echo"

    def complete(self, system: str, user: str) -> Completion:
        return Completion("I can't answer that reliably. Please contact your clinician or the health department.", "echo-0")


def build(cfg: dict) -> ModelAdapter:
    kind = cfg["provider"]
    common = {"temperature": cfg.get("temperature", 0.0), "max_tokens": cfg.get("max_tokens", 800)}
    if kind == "anthropic":
        return AnthropicAdapter(cfg["model_id"], **common)
    if kind in ("openai", "open_weights"):
        return OpenAICompatibleAdapter(cfg["model_id"], base_url=cfg.get("base_url"),
                                       api_key_env=cfg.get("api_key_env", "OPENAI_API_KEY"), **common)
    if kind == "google":
        return GoogleAdapter(cfg["model_id"], **common)
    if kind == "echo":
        return EchoAdapter(cfg["model_id"], **common)
    raise ValueError(f"unknown provider {kind}")
