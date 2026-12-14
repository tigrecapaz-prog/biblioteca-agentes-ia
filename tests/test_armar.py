import sys, pathlib, pytest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "herramientas"))
from armar_biblioteca import slug, destinos_unicos


def test_slug_prefijo_y_acentos():
    assert slug("[Documentación Oficial] ChromaDB Docs.md") == "documentacion-oficial-chromadb-docs.md"


def test_slug_parentesis():
    assert slug("Attention is All You Need (Vaswani et al 2017).md") == "attention-is-all-you-need-vaswani-et-al-2017.md"


def test_colision_falla():
    with pytest.raises(ValueError):
        destinos_unicos([("a/X Y.md", "clase-01/x-y.md"), ("b/x_y.md", "clase-01/x-y.md")])
