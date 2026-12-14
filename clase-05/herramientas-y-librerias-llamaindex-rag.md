---
title: LlamaParse Platform Quickstart | Developer Documentation
description: Install the SDK, get an API key, and run your first call against Parse, Extract, Classify, Split, Sheets, or Index — all from one platform.
---

**Build document agents powered by agentic OCR.**

LlamaParse is the enterprise platform for turning documents into production AI pipelines. One API key, one SDK, and six composable products: **Parse** (agentic OCR), **Extract** (structured data), **Classify**, **Split**, **Sheets**, and **Index**.

Using a coding agent?

Give your AI agent access to these docs: `claude mcp add llama-index-docs --transport http https://developers.llamaindex.ai/mcp` — [More options](/python/shared/mcp/index.md)

## Install

- [Python](#tab-panel-0)
- [TypeScript](#tab-panel-1)

Terminal window

```
pip install llama-cloud>=2.1
```

Terminal window

```
npm install @llamaindex/llama-cloud
```

Set your API key:

Terminal window

```
export LLAMA_CLOUD_API_KEY=llx-...
```

[Get an API key](general/api_key) from the [LlamaCloud dashboard](https://cloud.llamaindex.ai).

---

## Which product do I want?

Map what you’re trying to do to the right product:

| I want to…                                                                                                                                | Use                                      |
| ----------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| Turn PDFs, scans, or images into clean LLM-ready text                                                                                     | **[Parse](parse/)**                      |
| Pull structured JSON out of documents that matches my schema                                                                              | **[Extract](extract/)**                  |
| Route documents into categories with natural-language rules                                                                               | **[Classify](classify/)**                |
| Split concatenated documents into their logical parts                                                                                     | **[Split](split/)**                      |
| Work with spreadsheet-like data and reason over rows                                                                                      | **[Sheets](sheets/)**                    |
| Build a hosted vector search pipeline for RAG                                                                                             | **[Index](cloud-index/getting_started)** |
| New here? Start with **Parse**—it’s the foundation most pipelines build on. Or scroll down for a runnable snippet in every product below. |                                          |

---

## Quick Start

- [Parse](#tab-panel-2)
- [Extract](#tab-panel-3)
- [Classify](#tab-panel-4)
- [Split](#tab-panel-5)
- [Sheets](#tab-panel-6)
- [Index](#tab-panel-7)

Agentic OCR and parsing for 130+ formats. Turn PDFs and scans into LLM-ready text—the foundation for document agents.

Python (python)

Copy as agent context

```
from llama_cloud import LlamaCloud


client = LlamaCloud()  # Uses LLAMA_CLOUD_API_KEY env var


# Upload and parse a document
file = client.files.create(file="document.pdf", purpose="parse")
result = client.parsing.parse(
    file_id=file.id,
    tier="agentic",
    version="latest",
    expand=["markdown"],
)


# Get markdown output
print(result.markdown.pages[0].markdown)
```

Copy as agent context

```
import LlamaCloud from '@llamaindex/llama-cloud';
import fs from 'fs';


const client = new LlamaCloud(); // Uses LLAMA_CLOUD_API_KEY env var


// Upload and parse a document
const file = await client.files.create({
  file: fs.createReadStream('document.pdf'),
  purpose: 'parse',
});
const result = await client.parsing.parse({
  file_id: file.id,
  tier: 'agentic',
  version: 'latest',
  expand: ['markdown']
});


// Get markdown output
console.log(result.markdown.pages[0].markdown);
```

[Full Guide](parse/getting_started/) | [Examples](parse/examples/) | [Tiers & Pricing](parse/guides/tiers/)

Structured data from documents with custom schemas. Feed agents with clean entities, tables, and fields.

Python (python)

Copy as agent context

```
from pydantic import BaseModel, Field
from llama_cloud import LlamaCloud


# Define your schema
class Resume(BaseModel):
    name: str = Field(description="Full name of candidate")
    email: str = Field(description="Email address")
    skills: list[str] = Field(description="Technical skills")


client = LlamaCloud()


# Upload and extract
file = client.files.create(file="resume.pdf", purpose="extract")
job = client.extract.create(
    document_input_value=file.id,
    config={
        "extract_options": {
            "data_schema": Resume.model_json_schema(),
            "tier": "agentic",
        },
    },
)
print(job.extract_result)
```

Copy as agent context

```
import LlamaCloud from '@llamaindex/llama-cloud';
import { z } from 'zod';
import fs from 'fs';


// Define your schema with Zod
const ResumeSchema = z.object({
  name: z.string().describe('Full name of candidate'),
  email: z.string().describe('Email address'),
  skills: z.array(z.string()).describe('Technical skills'),
});


const client = new LlamaCloud();


// Upload and extract
const file = await client.files.create({
  file: fs.createReadStream('resume.pdf'),
  purpose: 'extract',
});
let job = await client.extract.create({
  document_input_value: file.id,
  config: {
    extract_options: {
      data_schema: ResumeSchema,
      tier: 'agentic',
    },
  },
});
console.log(job.extract_result);
```

[Full Guide](extract/sdk/) | [Examples](extract/examples/) | [Schema Design](extract/guides/schema_design/)

Beta

This feature is currently in beta.

Categorize documents with natural-language rules. Pre-processing for extraction, parsing, or indexing.

Python (python)

Copy as agent context

```
from llama_cloud import LlamaCloud


client = LlamaCloud()


# Upload a document
file = client.files.create(file="document.pdf", purpose="classify")


# Classify with natural language rules
result = client.classifier.classify(
    file_ids=[file.id],
    rules=[
        {
            "type": "invoice",
            "description": "Documents with invoice numbers, line items, and totals"
        },
        {
            "type": "receipt",
            "description": "Short POS receipts with merchant and total"
        },
        {
            "type": "contract",
            "description": "Legal agreements with terms and signatures"
        },
    ],
    mode="FAST",  # or "MULTIMODAL" for visual docs
)


for item in result.items:
    print(f"Type: {item.result.type}, Confidence: {item.result.confidence}")
```

Copy as agent context

```
import LlamaCloud from '@llamaindex/llama-cloud';
import fs from 'fs';


const client = new LlamaCloud();


// Upload a document
const file = await client.files.create({
  file: fs.createReadStream('document.pdf'),
  purpose: 'classify',
});


// Classify with natural language rules
const result = await client.classifier.classify({
  file_ids: [file.id],
  rules: [
    {
      type: 'invoice',
      description: 'Documents with invoice numbers, line items, and totals',
    },
    {
      type: 'receipt',
      description: 'Short POS receipts with merchant and total',
    },
    {
      type: 'contract',
      description: 'Legal agreements with terms and signatures',
    },
  ],
  mode: 'FAST', // or 'MULTIMODAL' for visual docs
});


for (const item of result.items) {
  if (item.result) {
    console.log(`Type: ${item.result.type}, Confidence: ${item.result.confidence}`);
  }
}
```

[Full Guide](classify/sdk/) | [Examples](classify/examples/)

Beta

This feature is currently in beta.

Segment concatenated PDFs into logical sections. AI-powered classification to split combined documents.

Python (python)

Copy as agent context

```
from llama_cloud import LlamaCloud


client = LlamaCloud()


# Upload a combined PDF
file = client.files.create(file="combined.pdf", purpose="split")


# Split into logical sections
result = await client.beta.split.split(
    categories=[
        {
            "name": "invoice",
            "description": "Commercial document with line items and totals"
        },
        {
            "name": "contract",
            "description": "Legal agreement with terms and signatures"
        },
    ],
    document_input={"type": "file_id", "value": file.id},
)


for segment in result.result.segments:
    print(f"Pages {segment.pages}: {segment.category} ({segment.confidence_category})")
```

Copy as agent context

```
import LlamaCloud from '@llamaindex/llama-cloud';
import fs from 'fs';


const client = new LlamaCloud();


// Upload a combined PDF
const file = await client.files.create({
  file: fs.createReadStream('combined.pdf'),
  purpose: 'split',
});


// Split into logical sections
const result = await client.beta.split.split({
  categories: [
    {
      name: 'invoice',
      description: 'Commercial document with line items and totals',
    },
    {
      name: 'contract',
      description: 'Legal agreement with terms and signatures',
    },
  ],
  document_input: { type: 'file_id', value: file.id },
});


for (const segment of result.result.segments) {
  console.log(`Pages ${segment.pages}: ${segment.category} (${segment.confidence_category})`);
}
```

[Full Guide](split/getting_started/) | [Examples](split/examples/)

Beta

This feature is currently in beta.

Extract tables and metadata from messy spreadsheets. Output as Parquet files with rich cell metadata.

Python (python)

Copy as agent context

```
from llama_cloud import LlamaCloud


client = LlamaCloud()


# Upload a spreadsheet
file = client.files.create(file="spreadsheet.xlsx", purpose="parse")


# Extract tables and regions
result = client.beta.sheets.parse(
    file_id=file.id,
    config={"generate_additional_metadata": True},
)


# Print extracted regions
print(f"Found {len(result.regions)} regions")
for region in result.regions:
    print(f"  - {region.region_id}: {region.title} ({region.location})")
```

Copy as agent context

```
import LlamaCloud from '@llamaindex/llama-cloud';
import fs from 'fs';


const client = new LlamaCloud();


// Upload a spreadsheet
const file = await client.files.create({
  file: fs.createReadStream('spreadsheet.xlsx'),
  purpose: 'parse',
});


// Extract tables and regions
const result = await client.beta.sheets.parse({
  file_id: file.id,
  config: { generate_additional_metadata: true },
});


// Print extracted regions
console.log(`Found ${result.regions?.length || 0} regions`);
for (const region of result.regions || []) {
  console.log(`  - ${region.region_id}: ${region.title} (${region.location})`);
}
```

[Full Guide](sheets/) | [Examples](sheets/examples/coding_agent/)

Ingest, chunk, and embed into searchable indexes. Power RAG and retrieval for document agents. Index is designed for UI-first setup with SDK integration. Start in the LlamaCloud dashboard to create your index, then integrate:

Python (python)

Copy as agent context

```
from llama_cloud import LlamaCloud


client = LlamaCloud()  # Uses LLAMA_CLOUD_API_KEY env var


# Retrieve relevant nodes from the index
results = client.pipelines.retrieve(
    pipeline_id="your-pipeline-id",
    query="Your query here",
    # -- Customize search behavior --
    # dense_similarity_top_k=20,
    # sparse_similarity_top_k=20,
    # alpha=0.5,
    # -- Control reranking behavior --
    # enable_reranking=True,
    # rerank_top_n=5,
)


for n in results.retrieval_nodes:
    print(f"Score: {n.score}, Text: {n.node.text}")
```

Copy as agent context

```
import LlamaCloud from '@llamaindex/llama-cloud';


const client = new LlamaCloud(); // Uses LLAMA_CLOUD_API_KEY env var


// Retrieve relevant nodes from the index
const results = await client.pipelines.retrieve('your-pipeline-id', {
  query: 'Your query here',
  // -- Customize search behavior --
  // dense_similarity_top_k: 20,
  // sparse_similarity_top_k: 20,
  // alpha: 0.5,
  // -- Control reranking behavior --
  // enable_reranking: true,
  // rerank_top_n: 5,
});


for (const node of results.retrieval_nodes || []) {
  console.log(`Score: ${node.score}, Text: ${node.node?.text}`);
}
```

[Full Guide](cloud-index/getting_started/) | [Examples](cloud-index/examples/)

---

## LlamaParse Agent Skills

[Download Skills](https://github.com/run-llama/llamaparse-agent-skills/releases/download/latest/skills-latest.zip)

### Available Skills

- **llamaparse**: Advanced parsing for PDFs, docs, presentations and images (charts, tables, embedded visuals). Requires `LLAMA_CLOUD_API_KEY` and Node 18+.
- **liteparse**: Local-first, fast parsing for text-dense PDFs and docs. No API key needed, requires `@llamaindex/liteparse` globally installed and Node 18+.

### Installation

You can install LlamaParse Agent Skills using the [`skills`](https://skills.sh) CLI:

Terminal window

```
npx skills add run-llama/llamaparse-agent-skills
```

Or, if you wish to download only one skill:

Terminal window

```
npx skills add run-llama/llamaparse-agent-skills --skill llamaparse # or the name of another skill
```

You can also download the skills folder in `.zip` format from [GitHub Releases](https://github.com/run-llama/llamaparse-agent-skills/releases/download/latest/skills-latest.zip).

---

## Resources

[Python SDK ](https://github.com/run-llama/llama-cloud-py)pip install llama-cloud

[TypeScript SDK ](https://github.com/run-llama/llama-cloud-ts)npm install @llamaindex/llama-cloud
---
title: Overview of Parse | Developer Documentation
description: Parse is an agentic document parser built for LLM pipelines—layout-aware OCR that turns PDFs, scans, tables, and charts into clean markdown, text, or JSON.
---

[Parse in 60 seconds](https://www.youtube.com/embed/5-LHEevDG7k)

**Parse is an agentic document parser built for LLM pipelines.** It reads tables, charts, scanned pages, and 130+ file types with layout-aware accuracy that generic OCR and PDF-to-text tools can’t match—and hands you clean markdown, text, or JSON ready to feed straight into your model.

## What teams build with Parse

- **Financial RAG** — parse tables, footnotes, and charts in 10-Ks, earnings reports, and investor decks without losing cell structure.
- **Compliance workflows** — turn filings, transcripts, and policy documents into clean text for automated review and flagging.
- **Contract intelligence** — preserve section hierarchy and extract clauses with custom prompts.
- **Medical & insurance records** — parse scanned claims, lab reports, and intake forms with reliable field extraction.
- **Operational documents** — extract fields from tickets, orders, invoices, and forms for downstream workflows.
- **Scientific & technical literature** — handle multi-column layouts, equations, figures, and references from research papers and manuals.

## Why Parse

High-quality document parsing is one of the most overlooked—yet crucial—steps in the LLM stack. Models can only reason with the information you give them, and most real-world documents are hard to interpret out of the box: multi-column layouts, merged table cells, charts embedded as images, handwritten annotations, scanned pages at odd angles.

**Most parsers are bounding-box detectors bolted onto an OCR engine.** Parse is different. It uses generative models for end-to-end document understanding, so layout, structure, tables, charts, and text all come out of the same reasoning pass—instead of getting stitched back together from dozens of fragile heuristics. That’s why it handles complex real-world documents where traditional parsers break down.

### Parse vs. feeding PDFs directly to an LLM

For a single short document, passing the raw PDF to a multimodal model often works fine. At scale it breaks down: tables lose structure, scanned pages produce noisy OCR, and token cost scales linearly with raw page content regardless of whether it carried useful signal. Parse does the structural work once, upstream, so downstream models only see clean, layout-aware input.

![Side-by-side: a raw PDF table rendered by a generic parser versus Parse preserving the cell structure as clean markdown.](/_astro/parse_comparison.h1v__IZo_Z1wnDtT.png)

## Your first parse in 5 lines

```
from llama_cloud import LlamaCloud


client = LlamaCloud()  # reads LLAMA_CLOUD_API_KEY
file = client.files.create(file="doc.pdf", purpose="parse")
result = client.parsing.parse(file_id=file.id, tier="agentic", version="latest")
print(result.markdown.pages[0].markdown)
```

Full setup for Python, TypeScript, REST, and the Web UI → **[Getting Started](/llamaparse/parse/getting_started/index.md)**.

Using Claude Code, Cursor, or another coding agent?

Install the Parse agent skill and your coding agent can parse documents on the fly as part of its reasoning:

Terminal window

```
npx skills add run-llama/llamaparse-agent-skills --skill llamaparse
```

Once installed, your agent can parse any file, extract tables, and pull images without you writing a single line of SDK code. [Learn more →](/llamaparse/parse/getting_started/#alternative-use-a-coding-agent/index.md)

## Core Features

- **Flexible tiers** — pick the right cost-to-accuracy tradeoff for every job:

  - **Agentic Plus** — state-of-the-art models for maximum accuracy on the hardest documents.
  - **Agentic** — advanced parsing agents for complex, visually rich files.
  - **Cost Effective** — balanced performance and cost for everyday workloads.
  - **Fast** — lowest-latency, lowest-cost tier for plain-text documents at high volume; returns text and spatial text only (no markdown).

  See the full [tier comparison →](/llamaparse/parse/guides/tiers/index.md)

- **Layout-aware table extraction** — accurately recover tables from PDFs, scans, and images with cell structure preserved, so downstream models and spreadsheets get the data right the first time.

- **Chart & diagram parsing** — extract charts, plots, and diagrams into structured data so LLMs can reason over the numbers, not just the pixels.

- **Custom prompts & output schemas** — steer the parser with natural-language instructions or structured output schemas to shape the result to your pipeline.

- **Cost Optimizer — pay premium prices only on the pages that need it.** Parse routes each page in your document to the right tier automatically: simple pages go to the cheaper `cost_effective` tier, complex pages (tables, charts, multi-column layouts, diagrams) stay on your premium tier, and both run in parallel so there’s no latency penalty. [Learn more →](/llamaparse/parse/guides/configuring-parse/#cost-optimizer/index.md)

- **130+ file types** — PDF, DOCX, PPTX, XLSX, HTML, JPEG, PNG, XML, EPUB, and [many more →](/llamaparse/general/supported_document_types/index.md).

- **Production-ready** — automatic caching, webhooks, page-level controls, and versioned tiers you can pin for reproducible output in production.

## Workflow

1. **Connect your documents** Upload or stream documents via our API, SDKs, or Web UI—with built-in connectors for enterprise data sources.

2. **Configure your parsing** Pick a tier for a quick start, or define a custom configuration with specific models, output formats, and parsing instructions for your use case.

3. **Get clean, structured results** Receive parsed output your pipeline can consume directly—see [Output Options](/llamaparse/parse/guides/configuring-parse/#output-options/index.md) for the full list.
---
title: Getting Started | Developer Documentation
description: Step-by-step guide to building a RAG application with Index, including index setup, configuration, and integration with your application.
---

Using a coding agent?

Give your AI agent access to these docs: `claude mcp add llama-index-docs --transport http https://developers.llamaindex.ai/mcp` — [More options](/python/shared/mcp/index.md)

## Overview

Index is part of the LlamaCloud platform (which includes LlamaParse, LlamaExtract, LlamaAgents, and other products). It makes it easy to set up a highly scalable & customizable data ingestion pipeline for your RAG use case. No need to worry about scaling challenges, document management, or complex file parsing.

Index offers all of this through a no-code UI, REST API / clients, and seamless integration with our popular python & typescript framework.

Connect your index to your [data sources](../integrations/data_sources/), set your parse parameters & embedding model, and the index automatically handles syncing your data into your [vector databases](../integrations/data_sinks/). From there, we offer an easy-to-use interface to query your indexes and retrieve relevant ground truth information from your input documents.

Index v1 availability

Index v1 is only available for projects that already have existing index pipelines. If your project does not have any existing pipelines, the Index feature will not appear in the navigation. New projects should use the API/SDK to manage pipelines programmatically.

## Prerequisites

1. [Sign up for an account](https://cloud.llamaindex.ai)
2. Prepare an API key for your preferred embedding model service (e.g. OpenAI).

## Sign in

Sign in via <https://cloud.llamaindex.ai/>

You should see options to sign in via Google, Github, Microsoft, or email.

![sign-in](/_astro/login.BlvlZg95_ZeW2ar.png)

## Set up an index via UI

Navigate to `Index` feature via the left navbar. ![new pipeline](/_astro/new_index.CS9YbmGb_ZY0fLl.png)

Click the `Create Index` button. You should see a index configuration form. ![configure](/_astro/configure.e94fwLyG_Z2f1XUi.png)

Configure data source - file upload

Click `Select a data source` dropdown and select `Files` ![data source](/_astro/data_source.D7Q7zDzD_Murdv.png)

Drag files into file pond or `click to browse`. ![file upload](/_astro/file_upload.eFPLj_OD_Z2wc2BW.png)

[See full list of data sources and specifications](../integrations/data_sources/)

Configure data sink - managed

Select `Fully Managed` data sink. ![data source](/_astro/data_sink._ZF17cvC_KT1yI.png)

[See full list of data sinks and specifications](../integrations/data_sinks/)

Configure embedding model - OpenAI

Select `OpenAI Embedding` and put in your API key. ![embed model](/_astro/embed_model.DbJv8EHi_Z1LTl9V.png)

See [full list of supported embedding models](../integrations/embedding_models/)

Configure parsing & transformation settings

Toggle to enable or disable `Llama Parse`.

Select `Auto` mode for best default transformation setting (specify desired chunks size & chunk overlap as necessary.)

`Manual` mode is coming soon, with additional customizability.

![data source](/_astro/parsing.DPBM_Dv8_wOMaW.png)

[More details about parsing & transformation settings](../parsing_transformation/).

After configuring the ingestion pipeline, click `Deploy Index` to kick off ingestion. ![deploy index](/_astro/deploy_index.CSLXiRFl_UCrSC.png)

## (Optional) Observe and manage your index via UI

You should see an index overview with the latest ingestion status. ![index overview](/_astro/index_overview.CAOwFwWz_Z28u5v9.png)

(optional) Test retrieval via playground

Navigate to `Playground` tab to test your retrieval endpoint.

Select between `Fast`, `Accurate`, and `Advanced` retrieval modes. Input test query and specify retrieval configurations (e.g. base retrieval and top n after re-ranking). ![data source](/_astro/playground.CWCTwTH4_tMk1.png)

(optional) Manage connected data sources (or uploaded files)

Navigate to `Data Sources` tab to manage your connected data sources.

You can upsert, delete, download, and preview uploaded files.

![manage files](/_astro/manage_files.DT-llgkp_1QNsO4.png)

## Integrate your retrieval endpoint into RAG/agent application

After setting up the index, we can now integrate the retrieval endpoint into our RAG/agent application. Here, we will use a colab notebook as example.

Obtain LlamaCloud API key

Navigate to `API Key` page from left sidebar. Click `Generate New Key` button. ![api key](/_astro/api_keys.DwipGkM3_ZfSkud.png)

Copy the API key to safe location. You will not be able to retrieve this again. [More detailed walkthrough](../../general/api_key/).

Setup your RAG/agent application - python notebook

Install latest python framework:

```
pip install llama-index
```

[See detail instructions](https://docs.llamaindex.ai/en/stable/getting_started/installation/)

Navigate to `Overview` tab. Click `Copy` button under `Retrieval Endpoint` card ![retrieval endpoint](/_astro/retrieval_endpoint.DMb0uUqx_Z1K90nx.png)

Now you have a minimal RAG application ready to use! ![colab example](/_astro/colab_example.B8MWqaOK_X25r4.png)

You can find demo colab notebook [here](https://colab.research.google.com/drive/19s2rLBOnLGmdEbXYxCDsUJ1xHQMkpRUD?usp=sharing).
