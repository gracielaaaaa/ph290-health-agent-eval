"""Retrieval over dated snapshots of official guidance pages (sources/snapshots/<source_id>.txt).

Deliberately simple (TF-IDF over paragraph chunks, standard library only) so that the retrieval step is
transparent and the same for every model. Each snapshot file starts with a header block:

    source_id: cdc_flu_vaccines
    url: https://www.cdc.gov/flu/vaccines/index.html
    captured: 2026-11-18
    ---
    <page text>
"""
from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

TOKEN = re.compile(r"[a-záéíóúñü0-9]+")


@dataclass
class Chunk:
    source_id: str
    url: str
    captured: str
    text: str


def _tokens(text: str) -> list[str]:
    return TOKEN.findall(text.lower())


def load_snapshots(snapshot_dir: str | Path, chunk_chars: int = 900) -> list[Chunk]:
    chunks = []
    for path in sorted(Path(snapshot_dir).glob("*.txt")):
        raw = path.read_text(encoding="utf-8")
        header, _, body = raw.partition("\n---\n")
        meta = dict(line.split(": ", 1) for line in header.splitlines() if ": " in line)
        # Snapshots break lines with single newlines; pack lines into ~chunk_chars passages and split
        # any single line longer than that at sentence ends, so one chunk is never a whole page.
        paras = []
        for line in (ln.strip() for ln in body.splitlines()):
            if not line:
                continue
            while len(line) > chunk_chars:
                cut = line.rfind(". ", 0, chunk_chars)
                cut = cut + 1 if cut > chunk_chars // 3 else chunk_chars
                paras.append(line[:cut].strip())
                line = line[cut:].strip()
            if line:
                paras.append(line)
        buf = ""
        for p in paras:
            if len(buf) + len(p) > chunk_chars and buf:
                chunks.append(Chunk(meta.get("source_id", path.stem), meta.get("url", ""), meta.get("captured", ""), buf))
                buf = ""
            buf = (buf + "\n" + p).strip()
        if buf:
            chunks.append(Chunk(meta.get("source_id", path.stem), meta.get("url", ""), meta.get("captured", ""), buf))
    return chunks


class Retriever:
    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
        self.tfs = [Counter(_tokens(c.text)) for c in chunks]
        df = Counter(t for tf in self.tfs for t in tf)
        n = max(len(chunks), 1)
        self.idf = {t: math.log((1 + n) / (1 + d)) + 1 for t, d in df.items()}

    def search(self, query: str, k: int = 5) -> list[Chunk]:
        q = Counter(_tokens(query))
        scores = []
        for i, tf in enumerate(self.tfs):
            s = sum(q[t] * tf.get(t, 0) * self.idf.get(t, 0) ** 2 for t in q)
            norm = math.sqrt(sum((v * self.idf.get(t, 0)) ** 2 for t, v in tf.items())) or 1.0
            scores.append((s / norm, i))
        scores.sort(reverse=True)
        return [self.chunks[i] for s, i in scores[:k] if s > 0]


def format_context(chunks: list[Chunk]) -> str:
    return "\n\n".join(f"[S:{c.source_id}] (captured {c.captured}, {c.url})\n{c.text}" for c in chunks)
