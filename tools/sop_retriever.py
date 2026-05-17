"""
SOP Retriever — hierarchical chunking + hybrid BM25/dense retrieval with RRF fusion.

Pipeline:
  1. Parse data/sop.md → split by ## SOP- section headers.
  2. Within each section, split on ### sub-headers; apply sliding-window (280 words,
     60-word overlap) to any sub-block that is still too long.
  3. Embed all chunks with paraphrase-multilingual-mpnet-base-v2 → FAISS IndexFlatIP.
  4. Build a BM25Okapi index over the same chunks (tokenised, lowercased).
  5. retrieve_sop(query, top_k, zone_filter):
       dense_hits  = FAISS top-(top_k*6)
       sparse_hits = BM25 top-(top_k*6)
       fused       = RRF(dense_hits, sparse_hits, k=60)
       return top_k after zone_filter

Index is persisted to data/sop.index + data/sop_chunks.json.
Delete those files to force a rebuild after SOP changes.
"""

import json
import os
import re
import pickle
from typing import List, Optional

import numpy as np
from pydantic import BaseModel

_DATA_DIR    = os.path.join(os.path.dirname(__file__), "..", "data")
_SOP_PATH    = os.path.join(_DATA_DIR, "sop.md")
_INDEX_PATH  = os.path.join(_DATA_DIR, "sop.index")
_CHUNKS_PATH = os.path.join(_DATA_DIR, "sop_chunks.json")
_BM25_PATH   = os.path.join(_DATA_DIR, "sop_bm25.pkl")

MODEL_NAME   = "paraphrase-multilingual-mpnet-base-v2"
CHUNK_WORDS  = 280   # target words per chunk
CHUNK_OVERLAP = 60   # overlap words between consecutive chunks from the same section


# ── Data model ────────────────────────────────────────────────────────────────

class SOPChunk(BaseModel):
    chunk_id: str              # e.g. "SOP-2.2#0"
    section_id: str            # e.g. "SOP-2.2"
    subsection_title: str      # subsection ### header, or "" if none
    title: str                 # section title from frontmatter
    body: str                  # the chunk text
    policy_zone: str           # GREEN | YELLOW | RED
    tags: List[str]
    parent_section: Optional[str]
    last_updated: str
    word_count: int


# ── Chunking ──────────────────────────────────────────────────────────────────

def _sliding_window(text: str, chunk_words: int, overlap: int) -> List[str]:
    """Split text into overlapping word-count windows."""
    words = text.split()
    if len(words) <= chunk_words:
        return [text]
    chunks = []
    start = 0
    while start < len(words):
        end = min(start + chunk_words, len(words))
        chunks.append(" ".join(words[start:end]))
        if end == len(words):
            break
        start += chunk_words - overlap
    return chunks


def _parse_and_chunk(sop_path: str) -> List[SOPChunk]:
    with open(sop_path, "r", encoding="utf-8") as f:
        raw = f.read()

    # Split into top-level section blocks on frontmatter boundaries
    section_blocks = re.split(r'(?=^---\nsection_id:)', raw, flags=re.MULTILINE)
    section_blocks = [b.strip() for b in section_blocks if b.strip()]

    all_chunks: List[SOPChunk] = []

    for block in section_blocks:
        fm_match = re.match(r'^---\n(.*?)\n---\n(.*)', block, re.DOTALL)
        if not fm_match:
            continue
        fm_raw, body = fm_match.group(1), fm_match.group(2).strip()

        fm: dict = {}
        for line in fm_raw.splitlines():
            if ':' in line:
                k, v = line.split(':', 1)
                fm[k.strip()] = v.strip()

        section_id = fm.get("section_id", "")
        title      = fm.get("title", "")
        zone       = fm.get("policy_zone", "GREEN")
        tags_raw   = fm.get("tags", "[]")
        updated    = fm.get("last_updated", "")
        tags       = [t.strip() for t in tags_raw.strip("[]").split(",") if t.strip()]

        # Derive parent: SOP-2.1 → SOP-2
        parent = None
        parts = section_id.split("-")
        if len(parts) == 2 and "." in parts[1]:
            parent = f"SOP-{parts[1].split('.')[0]}"

        # Remove duplicate ## SOP- header line
        body = re.sub(r'^## SOP-[^\n]+\n', '', body).strip()

        # Split body on ### sub-headers
        subsections = re.split(r'(?=^### )', body, flags=re.MULTILINE)

        chunk_idx = 0
        for sub in subsections:
            sub = sub.strip()
            if not sub:
                continue

            # Extract sub-header title if present
            sub_title_match = re.match(r'^### (.+)', sub)
            if sub_title_match:
                sub_title = sub_title_match.group(1).strip()
                sub_body  = sub[len(sub_title_match.group(0)):].strip()
            else:
                sub_title = ""
                sub_body  = sub

            # Sliding window on sub_body
            windows = _sliding_window(sub_body, CHUNK_WORDS, CHUNK_OVERLAP)
            for w in windows:
                w = w.strip()
                if not w:
                    continue
                chunk_id = f"{section_id}#{chunk_idx}"
                all_chunks.append(SOPChunk(
                    chunk_id=chunk_id,
                    section_id=section_id,
                    subsection_title=sub_title,
                    title=title,
                    body=w,
                    policy_zone=zone,
                    tags=tags,
                    parent_section=parent,
                    last_updated=updated,
                    word_count=len(w.split()),
                ))
                chunk_idx += 1

    return all_chunks


# ── Index building ────────────────────────────────────────────────────────────

def _embed_chunks(chunks: List[SOPChunk], model):
    texts = [
        f"{c.section_id} {c.title} {c.subsection_title}\n{c.body}"
        for c in chunks
    ]
    print(f"[sop_retriever] Embedding {len(texts)} chunks …")
    embeddings = model.encode(texts, show_progress_bar=False, normalize_embeddings=True)
    return np.array(embeddings, dtype=np.float32)


def _build_bm25(chunks: List[SOPChunk]):
    from rank_bm25 import BM25Okapi
    tokenised = [
        re.findall(r'\w+', (c.section_id + " " + c.title + " " + c.body).lower())
        for c in chunks
    ]
    return BM25Okapi(tokenised)


# ── Singleton retriever ───────────────────────────────────────────────────────

class SOPRetriever:
    def __init__(self):
        self._chunks: List[SOPChunk] = []
        self._index  = None   # FAISS
        self._bm25   = None   # BM25Okapi
        self._model  = None
        self._built  = False

    def _get_model(self):
        if self._model is None:
            from sentence_transformers import SentenceTransformer
            print(f"[sop_retriever] Loading embedding model: {MODEL_NAME}")
            self._model = SentenceTransformer(MODEL_NAME)
        return self._model

    def build(self):
        import faiss

        use_cache = (
            os.path.exists(_INDEX_PATH)
            and os.path.exists(_CHUNKS_PATH)
            and os.path.exists(_BM25_PATH)
        )

        if use_cache:
            print("[sop_retriever] Loading cached index …")
            self._index = faiss.read_index(_INDEX_PATH)
            with open(_CHUNKS_PATH, "r", encoding="utf-8") as f:
                self._chunks = [SOPChunk(**r) for r in json.load(f)]
            with open(_BM25_PATH, "rb") as f:
                self._bm25 = pickle.load(f)
        else:
            self._chunks = _parse_and_chunk(_SOP_PATH)
            model = self._get_model()
            embs  = _embed_chunks(self._chunks, model)

            dim   = embs.shape[1]
            index = faiss.IndexFlatIP(dim)
            index.add(embs)
            self._index = index

            self._bm25 = _build_bm25(self._chunks)

            # Persist
            faiss.write_index(index, _INDEX_PATH)
            with open(_CHUNKS_PATH, "w", encoding="utf-8") as f:
                json.dump([c.model_dump() for c in self._chunks], f,
                          ensure_ascii=False, indent=2)
            with open(_BM25_PATH, "wb") as f:
                pickle.dump(self._bm25, f)
            print(f"[sop_retriever] Index persisted ({len(self._chunks)} chunks).")

        self._built = True
        print(f"[sop_retriever] Ready — {len(self._chunks)} chunks indexed.")

    def _rrf(self, dense_ids: List[int], sparse_ids: List[int], k: int = 60) -> List[int]:
        """Reciprocal Rank Fusion."""
        scores: dict = {}
        for rank, idx in enumerate(dense_ids):
            scores[idx] = scores.get(idx, 0.0) + 1.0 / (k + rank + 1)
        for rank, idx in enumerate(sparse_ids):
            scores[idx] = scores.get(idx, 0.0) + 1.0 / (k + rank + 1)
        return sorted(scores, key=lambda i: scores[i], reverse=True)

    def retrieve_sop(
        self,
        query: str,
        top_k: int = 3,
        zone_filter: Optional[List[str]] = None,
    ) -> List[SOPChunk]:
        if not self._built:
            self.build()

        fetch_k = min(len(self._chunks), top_k * 8)

        # Dense retrieval
        model  = self._get_model()
        q_vec  = np.array(
            model.encode([query], normalize_embeddings=True), dtype=np.float32
        )
        _, dense_indices = self._index.search(q_vec, fetch_k)
        dense_ids = [int(i) for i in dense_indices[0] if i >= 0]

        # Sparse retrieval (BM25)
        tokens = re.findall(r'\w+', query.lower())
        bm25_scores  = self._bm25.get_scores(tokens)
        sparse_ids   = list(np.argsort(bm25_scores)[::-1][:fetch_k])

        # RRF fusion
        fused = self._rrf(dense_ids, sparse_ids)

        # Apply zone filter; deduplicate by section_id (keep highest-ranked chunk per section)
        results: List[SOPChunk] = []
        seen_sections: set = set()
        for idx in fused:
            if idx >= len(self._chunks):
                continue
            chunk = self._chunks[idx]
            if zone_filter and chunk.policy_zone not in zone_filter:
                continue
            if chunk.section_id in seen_sections:
                continue
            seen_sections.add(chunk.section_id)
            results.append(chunk)
            if len(results) >= top_k:
                break

        return results


# ── Module-level API ──────────────────────────────────────────────────────────

_retriever = SOPRetriever()


def retrieve_sop(
    query: str,
    top_k: int = 3,
    zone_filter: Optional[List[str]] = None,
) -> List[SOPChunk]:
    return _retriever.retrieve_sop(query, top_k=top_k, zone_filter=zone_filter)


def get_sections(section_ids: List[str]) -> List[SOPChunk]:
    """Return the first chunk for each requested section_id (in order)."""
    if not _retriever._built:
        _retriever.build()
    seen: set = set()
    result: List[SOPChunk] = []
    for sid in section_ids:
        for chunk in _retriever._chunks:
            if chunk.section_id == sid and sid not in seen:
                result.append(chunk)
                seen.add(sid)
                break
    return result


def build_index():
    _retriever.build()
