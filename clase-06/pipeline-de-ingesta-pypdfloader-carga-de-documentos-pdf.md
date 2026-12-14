# PyPDFLoader

> **Class** in `langchain_community`

📖 [View in docs](https://reference.langchain.com/python/langchain-community/document_loaders/pdf/PyPDFLoader)

Load and parse a PDF file using 'pypdf' library.

   This class provides methods to load and parse PDF documents, supporting various
   configurations such as handling password-protected files, extracting images, and
   defining extraction mode. It integrates the `pypdf` library for PDF processing and
   offers both synchronous and asynchronous document loading.

   Examples:
       Setup:

       .. code-block:: bash

           pip install -U langchain-community pypdf

       Instantiate the loader:

       .. code-block:: python

           from langchain_community.document_loaders import PyPDFLoader

           loader = PyPDFLoader(
               file_path = "./example_data/layout-parser-paper.pdf",
               # headers = None
               # password = None,
               mode = "single",
               pages_delimiter = "
",
               # extract_images = True,
               # images_parser = RapidOCRBlobParser(),
           )

       Lazy load documents:

       .. code-block:: python

           docs = []
           docs_lazy = loader.lazy_load()

           for doc in docs_lazy:
               docs.append(doc)
           print(docs[0].page_content[:100])
           print(docs[0].metadata)

       Load documents asynchronously:

       .. code-block:: python

           docs = await loader.aload()
           print(docs[0].page_content[:100])
           print(docs[0].metadata)

## Signature

```python
PyPDFLoader(
    self,
    file_path: Union[str, PurePath],
    password: Optional[Union[str, bytes]] = None,
    headers: Optional[dict] = None,
    extract_images: bool = False,
    *,
    mode: Literal['single', 'page'] = 'page',
    images_parser: Optional[BaseImageBlobParser] = None,
    images_inner_format: Literal['text', 'markdown-img', 'html-img'] = 'text',
    pages_delimiter: str = _DEFAULT_PAGES_DELIMITER,
    extraction_mode: Literal['plain', 'layout'] = 'plain',
    extraction_kwargs: Optional[dict] = None,
)
```

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `file_path` | `Union[str, PurePath]` | Yes | The path to the PDF file to be loaded. |
| `headers` | `Optional[dict]` | No | Optional headers to use for GET request to download a file from a web path. (default: `None`) |
| `password` | `Optional[Union[str, bytes]]` | No | Optional password for opening encrypted PDFs. (default: `None`) |
| `mode` | `Literal['single', 'page']` | No | The extraction mode, either "single" for the entire document or "page" for page-wise extraction. (default: `'page'`) |
| `pages_delimiter` | `str` | No | A string delimiter to separate pages in single-mode extraction. (default: `_DEFAULT_PAGES_DELIMITER`) |
| `extract_images` | `bool` | No | Whether to extract images from the PDF. (default: `False`) |
| `images_parser` | `Optional[BaseImageBlobParser]` | No | Optional image blob parser. (default: `None`) |
| `images_inner_format` | `Literal['text', 'markdown-img', 'html-img']` | No | The format for the parsed output. - "text" = return the content as is - "markdown-img" = wrap the content into an image markdown link, w/ link pointing to (`![body)(#)`] - "html-img" = wrap the content as the `alt` text of an tag and link to (`<img alt="{body}" src="#"/>`) (default: `'text'`) |
| `extraction_mode` | `Literal['plain', 'layout']` | No | “plain” for legacy functionality, “layout” extract text in a fixed width format that closely adheres to the rendered layout in the source pdf (default: `'plain'`) |
| `extraction_kwargs` | `Optional[dict]` | No | Optional additional parameters for the extraction process. (default: `None`) |

## Extends

- `BasePDFLoader`

## Constructors

```python
__init__(
    self,
    file_path: Union[str, PurePath],
    password: Optional[Union[str, bytes]] = None,
    headers: Optional[dict] = None,
    extract_images: bool = False,
    *,
    mode: Literal['single', 'page'] = 'page',
    images_parser: Optional[BaseImageBlobParser] = None,
    images_inner_format: Literal['text', 'markdown-img', 'html-img'] = 'text',
    pages_delimiter: str = _DEFAULT_PAGES_DELIMITER,
    extraction_mode: Literal['plain', 'layout'] = 'plain',
    extraction_kwargs: Optional[dict] = None,
) -> None
```

| Name | Type |
|------|------|
| `file_path` | `Union[str, PurePath]` |
| `password` | `Optional[Union[str, bytes]]` |
| `headers` | `Optional[dict]` |
| `extract_images` | `bool` |
| `mode` | `Literal['single', 'page']` |
| `images_parser` | `Optional[BaseImageBlobParser]` |
| `images_inner_format` | `Literal['text', 'markdown-img', 'html-img']` |
| `pages_delimiter` | `str` |
| `extraction_mode` | `Literal['plain', 'layout']` |
| `extraction_kwargs` | `Optional[dict]` |


## Properties

- `parser`

## Methods

- [`lazy_load()`](https://reference.langchain.com/python/langchain-community/document_loaders/pdf/PyPDFLoader/lazy_load)

---

[View source on GitHub](https://github.com/langchain-ai/langchain-community/blob/7c10a5fa327f6aaaf7c932822a9e5d144891406e/libs/community/langchain_community/document_loaders/pdf.py#L186)