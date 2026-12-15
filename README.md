# Healthcare Knowledge Navigator

A medical RAG assistant that retrieves and synthesizes information from clinical guidelines, research papers and treatment protocols, giving healthcare professionals evidence-based answers with citations and confidence scores.

## Extra endpoints

`POST /clinical/ask` returns the standard answer plus `disclaimer` and `low_confidence_warning` (true when confidence < 0.5).

> **Safety:** decision support for qualified professionals only. The sample guideline is fictional and not medical guidance. Validate clinically before any real-world use, and ingest only current, authoritative sources.

## How it works

```
files -> loaders -> chunking -> HybridIndex (dense vectors + BM25, RRF fusion, top 25)
      -> cross-encoder rerank -> top-k -> LLM answers only from numbered context, cites [n]
      -> confidence = retrieval strength + evidence breadth + citation grounding
```

`ragcore/` is the self-contained retrieval engine. With only `numpy` installed it falls back to a hashing embedder, a lexical reranker and extractive answers, so tests and demos need no models or API keys. Install `sentence-transformers` for real embeddings and a cross-encoder reranker, and set `ANTHROPIC_API_KEY` for synthesized answers.

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env && export $(grep -v '^#' .env | xargs)
uvicorn app.main:app --reload      # http://localhost:8000/docs
curl -X POST localhost:8000/ingest/samples
```

CLI: `python cli.py ingest sample_data && python cli.py ask "your question"`

Docker: `docker compose up --build`  |  Tests: `python -m unittest discover -s tests -v`

Common endpoints: `GET /health`, `POST /ingest` (pdf, md, txt, csv, json, html, code), `POST /ingest/samples`, `DELETE /sources/{name}`, `POST /ask`.

## Notes

- Sample data in `sample_data/` is synthetic.
- Index is numpy + JSON persisted in `data/` (good for thousands of docs); swap `ragcore/store.py` for pgvector/Qdrant at larger scale.
- Confidence is a retrieval-quality heuristic, not a calibrated probability.
- Add auth and rate limiting before exposing publicly.
