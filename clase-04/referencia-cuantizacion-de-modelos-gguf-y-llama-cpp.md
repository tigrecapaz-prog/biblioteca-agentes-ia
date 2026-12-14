---
course: "Certificación Profesional Gen AI Engineer"
source_scope: "material_complementario"
source_type: "markdown_original"
original_file: "clase4_lab_interactivo/[Referencia] Cuantizacion de Modelos - GGUF y llama.cpp.md"
class_number: "4"
relation_to_class: "material_complementario"
retrieval_priority: "media"
visible_to_student: true
converted_at: "2026-06-08T22:34:51"
notes: ""
---

# [Referencia] Cuantizacion de Modelos - GGUF y llama.cpp

# Cuantización de Modelos — GGUF y llama.cpp

Guía de referencia para entender cuantización: cómo los modelos grandes se comprimen para correr en hardware accesible.

## Links

- **llama.cpp GitHub:** https://github.com/ggerganov/llama.cpp
- **Hugging Face GGUF models:** https://huggingface.co/models?library=gguf
- **LM Studio (UI para modelos locales):** https://lmstudio.ai/
- **Quantization explainer (Hugging Face blog):** https://huggingface.co/blog/merve/quantization

## ¿Qué es GGUF?

Formato de archivo para modelos cuantizados compatible con llama.cpp. Ollama usa GGUF internamente.

## Niveles de cuantización más comunes

| Tipo | Bits | RAM aprox (7B) | Calidad |
|------|------|----------------|---------|
| Q2_K | 2-bit | ~3 GB | Baja |
| Q4_K_M | 4-bit | ~4.5 GB | Buena (recomendada) |
| Q5_K_M | 5-bit | ~5.5 GB | Muy buena |
| Q6_K | 6-bit | ~6.5 GB | Excelente |
| Q8_0 | 8-bit | ~8 GB | Casi lossless |
| F16 | 16-bit | ~14 GB | Full precision |

## Guía rápida para elegir

- **8 GB RAM disponible:** Q4_K_M para modelos 7B
- **16 GB RAM disponible:** Q8_0 para 7B o Q4_K_M para 13B
- **32 GB RAM disponible:** Q4_K_M para 30B o modelos más grandes

## En Ollama

Ollama elige la cuantización automáticamente, pero se puede especificar:

```bash
# Ver qué cuantización usa un modelo
ollama show llama3.1 --modelfile

# Descargar una variante específica
ollama pull llama3.1:8b-q4_K_M
```

## Relevancia para la clase

- Entender por qué un modelo de 7B puede correr en una laptop pero no uno de 70B
- El trade-off calidad/velocidad/memoria es una decisión de producto
- Q4_K_M es el punto dulce para mayoría de casos de uso
- LM Studio es una alternativa visual a Ollama para explorar modelos locales
