import json, pathlib, re, sys
RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "herramientas"))
from generar_indices import generar, TEMAS

CAT = json.loads((RAIZ / "catalogo.json").read_text(encoding="utf-8"))
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def test_links_relativos_resuelven():
    rotos, salida = [], generar(RAIZ)
    generados = {(RAIZ / r).resolve() for r in salida}
    for ruta, texto in salida.items():
        base = (RAIZ / ruta).parent
        for destino in LINK.findall(texto):
            if not destino.startswith("http") and not ((base / destino).resolve().exists() or (base / destino).resolve() in generados):
                rotos.append((ruta, destino))
    assert rotos == []


def test_cada_documento_en_su_clase_y_tambien_en():
    salida = generar(RAIZ)
    for e in CAT:
        if e["clase"] == "programa":
            assert e["archivo"] in salida["README.md"]
            continue
        carpetas = [e["archivo"].split("/")[0]] + [f"clase-{c}" for c in e["tambien_en"]]
        for carpeta in carpetas:
            nombre = e["archivo"].split("/")[-1]
            assert nombre in salida[f"{carpeta}/README.md"], (carpeta, e["archivo"])


def test_cada_tema_tiene_documentos():
    temas = generar(RAIZ)["temas.md"]
    for clave in TEMAS:
        seccion = temas.split(f'<a id="{clave}"></a>')[1].split("<a id=")[0]
        assert ".md)" in seccion, clave


def test_idempotente():
    assert generar(RAIZ) == generar(RAIZ)


def test_titulo_resumen_compartido():
    salida = generar(RAIZ)
    assert "[Resumen de las clases 5 y 6]" in salida["clase-06/README.md"]
    assert "[Resumen de las clases 7 y 8]" in salida["clase-08/README.md"]
