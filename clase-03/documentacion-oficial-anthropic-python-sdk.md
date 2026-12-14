# Anthropic Python SDK — Documentación Oficial

SDK oficial de Anthropic para interactuar con los modelos Claude desde Python.

## Links

- **Documentación oficial:** https://docs.anthropic.com/en/api/getting-started
- **Repositorio GitHub:** https://github.com/anthropics/anthropic-sdk-python
- **Referencia de la API:** https://docs.anthropic.com/en/api/messages
- **Guía de streaming:** https://docs.anthropic.com/en/api/messages-streaming

## Instalación

```bash
pip install anthropic
```

## Uso básico

```python
import anthropic

client = anthropic.Anthropic(api_key="tu_api_key")

message = client.messages.create(
    model="claude-opus-4-8",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hola, Claude"}]
)
print(message.content[0].text)
```

## Relevancia para la clase

- Alternativa a OpenAI para llamadas sincrónicas y asincrónicas
- Streaming con `client.messages.stream()`
- Comparar patrones de cliente entre providers (OpenAI vs Anthropic)
- Manejo de errores y reintentos
