import json, pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[1]
TEMAS = {"fundamentos-llm", "prompting-razonamiento", "seguridad-guardrails", "python-apis-entorno",
         "modelos-locales", "embeddings-vectorstores", "rag-basico", "rag-avanzado-evaluacion",
         "agentes-tools", "memoria-contexto", "orquestacion-hitl", "multiagente", "despliegue-apis"}
CAT = json.loads((RAIZ / "catalogo.json").read_text(encoding="utf-8"))


def test_descripciones_completas():
    assert [e["archivo"] for e in CAT if not e["descripcion"].strip()] == []


def test_temas_validos_y_presentes_salvo_programa():
    for e in CAT:
        assert set(e["temas"]) <= TEMAS, e["archivo"]
        if e["clase"] != "programa":
            assert e["temas"], e["archivo"]


def test_archivos_existen():
    assert [e["archivo"] for e in CAT if not (RAIZ / e["archivo"]).is_file()] == []
