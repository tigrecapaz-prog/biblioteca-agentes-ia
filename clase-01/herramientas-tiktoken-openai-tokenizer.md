# tiktoken — Tokenizador oficial de OpenAI

Librería Python oficial de OpenAI para tokenizar texto. Permite contar tokens antes de hacer llamadas a la API y entender el impacto en costos.

## Links

- **Repositorio GitHub:** https://github.com/openai/tiktoken
- **Tokenizador visual interactivo:** https://platform.openai.com/tokenizer
- **Precios por token (OpenAI):** https://openai.com/pricing

## Uso básico

```python
import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")
tokens = enc.encode("Hola, ¿cuántos tokens soy?")
print(f"Tokens: {len(tokens)}")
```

## Relevancia para la clase

- Entender que token ≠ palabra (BPE)
- Calcular costos de prompts antes de ejecutarlos
- Comparar costo entre idiomas (español suele usar más tokens que inglés)
- Optimizar prompts para reducir gasto en producción
