# MTEB Leaderboard — Massive Text Embedding Benchmark

Benchmark de referencia para comparar modelos de embeddings en múltiples tareas: retrieval, clasificación, clustering, similaridad semántica, etc.

## Links

- **Leaderboard oficial (HuggingFace):** https://huggingface.co/spaces/mteb/leaderboard
- **Paper original:** https://arxiv.org/abs/2210.07316
- **Guía de uso y mejores prácticas:** https://huggingface.co/blog/lyon-nlp-group/mteb-leaderboard-best-practices

## Cómo usarlo

1. Filtrar por tarea → elegir **Retrieval** para casos RAG
2. Comparar modelos por dimensión, velocidad y score
3. Considerar: tamaño del modelo vs performance en español

## Modelos destacados para RAG (revisar leaderboard para actualización)

- `text-embedding-3-small` / `text-embedding-3-large` (OpenAI)
- `embed-multilingual-v3.0` (Cohere) — bueno en español
- `sentence-transformers/all-MiniLM-L6-v2` — liviano, open source
- `BAAI/bge-m3` — multilingüe, open source, muy competitivo

## Relevancia para la clase

- Elegir el modelo de embeddings correcto antes de construir un vector store
- Entender el trade-off: dimensión alta = más precisión, más costo de almacenamiento
- Los scores de MTEB no siempre predicen bien en dominio específico — importante saberlo
