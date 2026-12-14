# Gemini API — SDK Python Completo (google-genai)

Documentación de referencia del SDK oficial de Google para usar modelos Gemini desde Python. Equivalente al SDK de OpenAI/Anthropic para el curso.

## Links

- **Documentación oficial:** https://ai.google.dev/gemini-api/docs
- **Referencia de la API Python:** https://googleapis.github.io/python-genai/
- **GitHub SDK:** https://github.com/googleapis/python-genai
- **Google AI Studio (API key + playground):** https://aistudio.google.com/
- **Modelos disponibles:** https://ai.google.dev/gemini-api/docs/models
- **Precios (tier gratuito disponible):** https://ai.google.dev/gemini-api/docs/pricing
- **Cookbook con ejemplos:** https://github.com/google-gemini/cookbook

## Instalación

```bash
pip install google-genai
```

> Nota: `google-generativeai` es el SDK anterior (deprecado). Usar `google-genai` para proyectos nuevos.

## Configuración

```python
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
```

## Llamada básica

```python
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="¿Qué es RAG?"
)
print(response.text)
```

## Con parámetros de generación (equivalente a OpenAI)

```python
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explicá RAG en 3 puntos",
    config=types.GenerateContentConfig(
        temperature=0.7,
        max_output_tokens=512,
        system_instruction="Eres un instructor de IA que explica conceptos de forma clara y concisa."
    )
)
```

## Streaming

```python
for chunk in client.models.generate_content_stream(
    model="gemini-2.5-flash",
    contents="Escribí un ejemplo de pipeline RAG en Python"
):
    print(chunk.text, end="", flush=True)
```

## Chat con historial

```python
chat = client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        system_instruction="Eres un asistente técnico especializado en LLMs."
    )
)

r1 = chat.send_message("¿Qué es un vector store?")
print(r1.text)

r2 = chat.send_message("¿Y cómo lo integraría con RAG?")
print(r2.text)  # Mantiene el contexto del mensaje anterior
```

## Async (para integrar con FastAPI)

```python
import asyncio
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

async def generar_async(prompt: str) -> str:
    response = await client.aio.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text
```

## Contar tokens antes de llamar

```python
token_count = client.models.count_tokens(
    model="gemini-2.5-flash",
    contents="¿Cuántos tokens tiene este mensaje?"
)
print(f"Tokens: {token_count.total_tokens}")
```

## Modelos recomendados por caso de uso (junio 2026)

| Modelo | Contexto | Mejor para |
|--------|----------|-----------|
| `gemini-2.5-flash` | 1M tokens | General, APIs de producción, RAG |
| `gemini-2.5-pro` | 1M tokens | Razonamiento complejo, código avanzado |
| `gemini-2.5-flash-lite` | 1M tokens | Alto volumen, costo mínimo |

## Comparativa de precios referencial (verificar en docs)

- `gemini-2.5-flash`: ~$0.075 / 1M tokens input (con tier gratuito diario)
- `gpt-4o`: ~$2.50 / 1M tokens input
- `claude-opus-4`: ~$15 / 1M tokens input

Gemini Flash es significativamente más económico para prototipos y producción de alto volumen.
