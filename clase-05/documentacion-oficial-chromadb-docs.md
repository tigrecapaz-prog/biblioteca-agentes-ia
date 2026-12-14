> ## Documentation Index
> Fetch the complete documentation index at: https://docs.trychroma.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Introduction

> Chroma is the open-source data infrastructure for AI. It comes with everything you need to get started built-in.

Chroma gives you everything you need for retrieval: store embeddings with metadata, search with dense and sparse vectors, filter by metadata, and retrieve across text, images, and more.

## What Chroma Offers

<Columns cols={3}>
  <Card title="Document Storage" icon="database" href="/docs/collections/add-data">
    Store documents and metadata.
  </Card>

  <Card title="Embeddings" icon="microchip" href="/docs/embeddings/embedding-functions">
    Use any embedding model. OpenAI, Cohere, Hugging Face, sentence-transformers, and more.
  </Card>

  <Card title="Vector Search" icon="magnifying-glass" href="/docs/querying-collections/query-and-get">
    Dense, sparse, and hybrid search. Query by similarity and combine multiple search strategies.
  </Card>

  <Card title="Full-Text & Regex Search" icon="font" href="/docs/querying-collections/full-text-search">
    Keyword and regex search over your data without embeddings.
  </Card>

  <Card title="Metadata Filtering" icon="filter" href="/docs/querying-collections/metadata-filtering">
    Filter results at query time by metadata conditions.
  </Card>

  <Card title="Multi-Modal Retrieval" icon="image" href="/docs/embeddings/multimodal">
    Index and search images, audio, and other modalities alongside text.
  </Card>
</Columns>

## Quickstart

<Columns cols={2}>
  <Card title="Getting Started with the Chroma SDK" icon="python" iconType="brands" href="/docs/overview/getting-started">
    Create a self-hosted or cloud database and add data to it using the Chroma SDK.
  </Card>

  <Card title="Create a Chroma Cloud Database" icon="cloud" href="https://www.trychroma.com/signup">
    Create a scalable, zero-ops Chroma Cloud database to store your AI data.
  </Card>
</Columns>

## Example Projects

<Columns cols={2}>
  <Card title="Agentic Search" icon="robot" href="/guides/build/agentic-search">
    Build agents that iteratively search and refine results for complex queries.
  </Card>

  <Card title="Code Search" icon="code" href="https://www.youtube.com/watch?v=Jw-4oC5HtK4">
    Index codebases to power coding agents using AST-aware chunking.
  </Card>
</Columns>

## Open Source

Chroma is licensed under [Apache 2.0](https://github.com/chroma-core/chroma/blob/main/LICENSE). Run it locally, self-host, or use [Chroma Cloud](https://trychroma.com) for a managed, serverless experience.
> ## Documentation Index
> Fetch the complete documentation index at: https://docs.trychroma.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Getting Started

> Chroma is the open-source data infrastructure for AI. It comes with everything you need to get started built-in, and runs on your machine.

export const YouTube = ({src, title, allow, allowFullScreen = true, referrerPolicy}) => {
  const [isVisible, setIsVisible] = useState(false);
  const wrapperRef = useRef(null);
  useEffect(() => {
    const wrapper = wrapperRef.current;
    if (!wrapper) return;
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) {
        setIsVisible(true);
        observer.disconnect();
      }
    }, {
      threshold: 0
    });
    observer.observe(wrapper);
    return () => observer.disconnect();
  }, []);
  return <div ref={wrapperRef}>
      {isVisible && <iframe src={src} title={title} allow={allow} className="w-full h-full" allowFullScreen={allowFullScreen} referrerPolicy={referrerPolicy} />}
    </div>;
};

export const Callout = ({title, children}) => <div className="my-6">
    <div className="relative pr-1.5 pb-1.5">
      <div className="absolute top-1.5 left-1.5 right-0 bottom-0 bg-blue-500 dark:bg-blue-600" />
      <div className="relative border border-black dark:border-gray-500 px-5 py-4 bg-white dark:bg-neutral-900">
        {title && <p className="block mb-2"><strong>{title}</strong></p>}
        {children}
      </div>
    </div>
  </div>;

<Tabs>
  <Tab title="Python" icon="python">
    <div className="w-full aspect-video">
      <YouTube src="https://www.youtube.com/embed/yvsmkx-Jaj0?si=DQHS2DkZ1mI9AkjB" title="YouTube video player" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen />
    </div>

    <Callout>
      For production, Chroma offers [Chroma Cloud](https://trychroma.com/signup?utm_source=docs-getting-started) - a fast, scalable, and serverless database-as-a-service. Get started in 30 seconds - \$5 in free credits included.
    </Callout>

    ## Install with AI

    Give the following prompt to Claude Code, Cursor, Codex, or your favorite AI agent. It will quickly set you up with Chroma.

    <CodeGroup>
      ```prompt Chroma Cloud expandable theme={null}
      In this directory create a new Python project with Chroma set up.
      Use a virtual environment.

      Write a small example that adds some data to a collection and queries it.
      Do not delete the data from the collection when it's complete.
      Run the script when you are done setting up the environment and writing the
      script. The output should show what data was ingested, what was the query,
      and the results.
      Your own summary should include this output so the user can see it.

      First, install `chromadb`.

      The project should be set up with Chroma Cloud. When you install `chromadb`,
      you get access to the Chroma CLI. You can run `chroma login` to authenticate.
      This will open a browser for authentication and save a connection profile
      locally.

      You can also use `chroma profile show` to see if the user already has an
      active profile saved locally. If so, you can skip the login step.

      Then create a DB using the CLI with `chroma db create chroma-getting-started`.
      This will create a DB with this name.

      Then use the CLI command `chroma db connect chroma-getting-started --env-file`.
      This will create a .env file in the current directory with the connection
      variables for this DB and account, so the CloudClient can be instantiated
      with chromadb.CloudClient(api_key=os.getenv("CHROMA_API_KEY"), ...).
      ```

      ```text OSS expandable theme={null}
      In this directory create a new Python project with Chroma set up.
      Use a virtual environment.

      Write a small example that adds some data to a collection and queries it.
      Do not delete the data from the collection when it's complete.
      Run the script when you are done setting up the environment and writing the
      script. The output should show what data was ingested, what was the query,
      and the results.
      Your own summary should include this output so the user can see it.

      Use Chroma's in-memory client: `chromadb.Client()`
      ```
    </CodeGroup>

    ## Install Manually

    <Steps titleSize="h3">
      <Step title="Install">
        <CodeGroup>
          ```bash pip theme={null}
          pip install chromadb
          ```

          ```bash poetry theme={null}
          poetry add chromadb
          ```

          ```bash uv theme={null}
          uv pip install chromadb
          ```
        </CodeGroup>
      </Step>

      <Step title="Create a Chroma Client">
        ```python Python theme={null}
        import chromadb
        chroma_client = chromadb.Client()
        ```
      </Step>

      <Step title="Create a collection">
        Collections are where you'll store your embeddings, documents, and any additional metadata. Collections index your embeddings and documents, and enable efficient retrieval and filtering. You can create a collection with a name:

        ```python Python theme={null}
        collection = chroma_client.create_collection(name="my_collection")
        ```
      </Step>

      <Step title="Add some text documents to the collection">
        Chroma will store your text and handle embedding and indexing automatically. You can also customize the embedding model. You must provide unique string IDs for your documents.

        ```python Python theme={null}
        collection.add(
            ids=["id1", "id2"],
            documents=[
                "This is a document about pineapple",
                "This is a document about oranges"
            ]
        )
        ```
      </Step>

      <Step title="Query the collection">
        You can query the collection with a list of query texts, and Chroma will return the n most similar results. It's that easy!

        ```python Python theme={null}
        results = collection.query(
            query_texts=["This is a query document about hawaii"], # Chroma will embed this for you
            n_results=2 # how many results to return
        )
        print(results)
        ```

        If n\_results is not provided, Chroma will return 10 results by default. Here we only added 2 documents, so we set n\_results=2.
      </Step>

      <Step title="Inspect Results">
        From the above - you can see that our query about hawaii is semantically most similar to the document about pineapple.

        ```python Python theme={null}
        {
          'documents': [[
              'This is a document about pineapple',
              'This is a document about oranges'
          ]],
          'ids': [['id1', 'id2']],
          'distances': [[1.0404009819030762, 1.243080496788025]],
          'uris': None,
          'data': None,
          'metadatas': [[None, None]],
          'embeddings': None,
        }
        ```
      </Step>

      <Step title="Try it out yourself">
        What if we tried querying with "This is a document about florida"? Here is a full example.

        ```python Python expandable theme={null}
        import chromadb
        chroma_client = chromadb.Client()

        # switch \`create_collection\` to \`get_or_create_collection\` to avoid creating a new collection every time
        collection = chroma_client.get_or_create_collection(name="my_collection")

        # switch \`add\` to \`upsert\` to avoid adding the same documents every time
        collection.upsert(
            documents=[
                "This is a document about pineapple",
                "This is a document about oranges"
            ],
            ids=["id1", "id2"]
        )

        results = collection.query(
            query_texts=["This is a query document about florida"], # Chroma will embed this for you
            n_results=2 # how many results to return
        )

        print(results)
        ```
      </Step>
    </Steps>

    ## Next steps

    In this guide we used Chroma's [in-memory client](/docs/run-chroma/clients#in-memory-client) for simplicity. It starts a Chroma server in-memory, so any data you ingest will be lost when your program terminates. You can use the [persistent client](/docs/run-chroma/clients#persistent-client) or run Chroma in [client-server mode](/docs/run-chroma/client-server) if you need data persistence.

    * Learn how to [Deploy Chroma](/guides/deploy/client-server-mode) to a server
    * Join Chroma's [Discord Community](https://discord.com/invite/MMeYNTmh3x) to ask questions and get help
    * Follow Chroma on [X (@trychroma)](https://twitter.com/trychroma) for updates
  </Tab>

  <Tab title="TypeScript" icon="js">
    <div className="w-full aspect-video">
      <YouTube src="https://www.youtube.com/embed/I1Xr1okBREc?si=yWlN4Ld9RSdM_JNx" title="YouTube video player" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen />
    </div>

    <Callout>
      For production, Chroma offers [Chroma Cloud](https://trychroma.com/signup?utm_source=docs-getting-started) - a fast, scalable, and serverless database-as-a-service. Get started in 30 seconds - \$5 in free credits included.
    </Callout>

    ## Install with AI

    Give the following prompt to Claude Code, Cursor, Codex, or your favorite AI agent. It will quickly set you up with Chroma.

    <CodeGroup>
      ```prompt Chroma Cloud expandable theme={null}
      In this directory create a new Typescript project with Chroma set up.

      Write a small example that adds some data to a collection and queries it.
      Do not delete the data from the collection when it's complete.
      Run the script when you are done setting up the environment and writing the
      script. The output should show what data was ingested, what was the query,
      and the results.
      Your own summary should include this output so the user can see it.

      First, install `chromadb`.

      The project should be set up with Chroma Cloud. When you install `chromadb`,
      you get access to the Chroma CLI. You can run `chroma login` to authenticate.
      This will open a browser for authentication and save a connection profile
      locally.

      You can also use `chroma profile show` to see if the user already has an
      active profile saved locally. If so, you can skip the login step.

      Then create a DB using the CLI with `chroma db create chroma-getting-started`.
      This will create a DB with this name.

      Then use the CLI command `chroma db connect chroma-getting-started --env-file`.
      This will create a .env file in the current directory with the connection
      variables for this DB and account, so the CloudClient can be instantiated
      with: new CloudClient().
      ```

      ```prompt OSS expandable theme={null}
      In this directory create a new Typescript project with Chroma set up.

      Write a small example that adds some data to a collection and queries it.
      Do not delete the data from the collection when it's complete.
      Run the script when you are done setting up the environment and writing the
      script. The output should show what data was ingested, what was the query,
      and the results.
      Your own summary should include this output so the user can see it.

      You will have to run a local Chroma server to make this work. When you install
      `chromadb` you get access to the Chroma CLI, which can start a local server
      for you with `chroma run`.

      Make sure to instruct the user on how to start a local Chroma server in your
      summary.
      ```
    </CodeGroup>

    ## Install Manually

    <Steps titleSize="h3">
      <Step title="Install">
        <CodeGroup>
          ```bash npm theme={null}
          npm install chromadb @chroma-core/default-embed
          ```

          ```bash pnpm theme={null}
          pnpm add chromadb @chroma-core/default-embed
          ```

          ```bash bun theme={null}
          bun add chromadb @chroma-core/default-embed
          ```

          ```bash yarn theme={null}
          yarn add chromadb @chroma-core/default-embed
          ```
        </CodeGroup>
      </Step>

      <Step title="Create a Chroma Client">
        Run the Chroma backend:

        <CodeGroup>
          ```bash npm theme={null}
          npx chroma run --path ./getting-started
          ```

          ```bash pnpm theme={null}
          pnpm exec chroma run --path ./getting-started
          ```

          ```bash bun theme={null}
          bunx chroma run --path ./getting-started
          ```

          ```bash yarn theme={null}
          yarn chroma run --path ./getting-started
          ```

          ```bash docker theme={null}
          docker pull chromadb/chroma
          docker run -p 8000:8000 chromadb/chroma
          ```
        </CodeGroup>

        Then create a client which connects to it:

        <CodeGroup>
          ```typescript TypeScript ESM theme={null}
          import { ChromaClient } from "chromadb";
          const client = new ChromaClient();
          ```

          ```typescript TypeScript CJS theme={null}
          const { ChromaClient } = require("chromadb");
          const client = new ChromaClient();
          ```
        </CodeGroup>
      </Step>

      <Step title="Create a collection">
        Collections are where you'll store your embeddings, documents, and any additional metadata. Collections index your embeddings and documents, and enable efficient retrieval and filtering. You can create a collection with a name:

        ```typescript TypeScript theme={null}
        const collection = await client.createCollection({
          name: "my_collection",
        });
        ```
      </Step>

      <Step title="Add some text documents to the collection">
        Chroma will store your text and handle embedding and indexing automatically. You can also customize the embedding model. You must provide unique string IDs for your documents.

        ```typescript TypeScript theme={null}
        await collection.add({
          ids: ["id1", "id2"],
          documents: [
            "This is a document about pineapple",
            "This is a document about oranges",
          ],
        });
        ```
      </Step>

      <Step title="Query the collection">
        You can query the collection with a list of query texts, and Chroma will return the n most similar results. It's that easy!

        ```typescript TypeScript theme={null}
        const results = await collection.query({
          queryTexts: ["This is a query document about hawaii"], // Chroma will embed this for you
          nResults: 2, // how many results to return
        });

        console.log(results);
        ```

        If n\_results is not provided, Chroma will return 10 results by default. Here we only added 2 documents, so we set n\_results=2.
      </Step>

      <Step title="Inspect Results">
        From the above - you can see that our query about hawaii is semantically most similar to the document about pineapple.

        ```typescript TypeScript theme={null}
        {
            documents: [
                [
                    'This is a document about pineapple',
                    'This is a document about oranges'
                ]
            ],
            ids: [
                ['id1', 'id2']
            ],
            distances: [[1.0404009819030762, 1.243080496788025]],
            uris: null,
            data: null,
            metadatas: [[null, null]],
            embeddings: null
        }
        ```
      </Step>

      <Step title="Try it out yourself">
        What if we tried querying with "This is a document about florida"? Here is a full example.

        ```typescript TypeScript expandable theme={null}
        import { ChromaClient } from "chromadb";
        const client = new ChromaClient();

        // switch `createCollection` to `getOrCreateCollection` to avoid creating a new collection every time
        const collection = await client.getOrCreateCollection({
          name: "my_collection",
        });

        // switch `addRecords` to `upsertRecords` to avoid adding the same documents every time
        await collection.upsert({
          documents: [
            "This is a document about pineapple",
            "This is a document about oranges",
          ],
          ids: ["id1", "id2"],
        });

        const results = await collection.query({
          queryTexts: ["This is a query document about florida"], // Chroma will embed this for you
          nResults: 2, // how many results to return
        });

        console.log(results);
        ```
      </Step>
    </Steps>

    ## Next steps

    * We offer [first class support](/docs/embeddings/embedding-functions) for various embedding providers via our embedding function interface. Each embedding function ships in its own npm package.
    * Learn how to [Deploy Chroma](/guides/deploy/client-server-mode) to a server
    * Join Chroma's [Discord Community](https://discord.com/invite/MMeYNTmh3x) to ask questions and get help
    * Follow Chroma on [X (@trychroma)](https://twitter.com/trychroma) for updates
  </Tab>

  <Tab title="Rust" icon="rust">
    Our Rust docs are hosted on [docs.rs](https://docs.rs/chroma/latest/chroma/)!

    ## Install Manually

    ```bash theme={null}
    cargo add chroma
    ```

    ## Create a Chroma Client

    Run the Chroma backend:

    ```bash theme={null}
    chroma run --path ./getting-started
    ```

    Then create a client which connects to it:

    ```rust theme={null}
    use chroma::ChromaHttpClient;

    let client = ChromaHttpClient::new(Default::default());
    ```

    ## Create a collection

    ```rust theme={null}
    let collection = client
        .create_collection("my_collection", None, None)
        .await?;
    ```

    ## Add some text documents to the collection

    The Rust client expects embeddings to be provided directly. Generate embeddings with your provider SDK, then pass them along with documents.

    ```rust theme={null}
    let embeddings = vec![vec![0.1, 0.2, 0.3], vec![0.4, 0.5, 0.6]];

    collection
        .add(
            vec!["id1".to_string(), "id2".to_string()],
            embeddings,
            Some(vec![
                Some("This is a document about pineapple".to_string()),
                Some("This is a document about oranges".to_string()),
            ]),
            None,
            None,
        )
        .await?;
    ```

    ## Query the collection

    ```rust theme={null}
    let results = collection
        .query(vec![vec![0.1, 0.2, 0.3]], Some(2), None, None, None)
        .await?;
    ```

    ## Next steps

    * Read the Rust API docs on [docs.rs](https://docs.rs/chroma/latest/chroma/)
    * Learn how to [Deploy Chroma](/guides/deploy/client-server-mode) to a server
    * Join Chroma's [Discord Community](https://discord.com/invite/MMeYNTmh3x) to ask questions and get help
  </Tab>
</Tabs>
> ## Documentation Index
> Fetch the complete documentation index at: https://docs.trychroma.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Building with AI

> Use LLMs to process unstructured data in your applications.

AI is a new type of programming primitive. Large language models (LLMs) let us write software which can process **unstructured** information in a **common sense** way.

Consider the task of writing a program to extract a list of people's names from the following paragraph:

> Now the other princes of the Achaeans slept soundly the whole night through, but Agamemnon son of Atreus was troubled, so that he could get no rest. As when fair Hera's lord flashes his lightning in token of great rain or hail or snow when the snow-flakes whiten the ground, or again as a sign that he will open the wide jaws of hungry war, even so did Agamemnon heave many a heavy sigh, for his soul trembled within him. When he looked upon the plain of Troy he marveled at the many watchfires burning in front of Ilion... - The Iliad, Scroll 10

Extracting names is easy for humans, but is very difficult using only traditional programming. Writing a general program to extract names from any paragraph is harder still.

However, with an LLM the task becomes almost trivial. We can simply provide the following input to an LLM:

> List the names of people in the following paragraph, separated by commas: Now the other princes of the Achaeans slept soundly the whole night through, but Agamemnon son of Atreus was troubled, so that he could get no rest. As when fair Hera's lord flashes his lightning in token of great rain or hail or snow when the snow-flakes whiten the ground, or again as a sign that he will open the wide jaws of hungry war, even so did Agamemnon heave many a heavy sigh, for his soul trembled within him. When he looked upon the plain of Troy he marveled at the many watchfires burning in front of Ilion... - The Iliad, Scroll 10

The output would correctly be:

> Agamemnon, Atreus, Hera

Integrating LLMs into software applications is as simple as calling an API. While the specifics of the API may vary between LLMs, most have converged on some common patterns:

* Calls to the API typically consist of parameters including a `model` identifier, and a list of `messages`.
* Each `message` has a `role` and `content`.
* The `system` role can be thought of as the *instructions* to the model.
* The `user` role can be thought of as the *data* to process.

For example, we can use AI to write a general purpose function that extracts names from input text.

<Tabs>
  <Tab title="OpenAI">
    <CodeGroup>
      ```python Python theme={null}
      import json
      import os
      import openai

      openai.api_key = os.getenv("OPENAI_API_KEY")

      def extract_names(text: str) -> list[str]:
          system_prompt = "You are a name extractor. The user will give you text, and you must return a JSON array of names mentioned in the text. Do not include any explanation or formatting."

          response = openai.ChatCompletion.create(
              model="gpt-4o",
              messages=[
                  {"role": "system", "content": system_prompt},
                  {"role": "user", "content": text}
              ]
          )

          response = response.choices[0].message["content"]
          return json.loads(response)
      ```

      ```typescript TypeScript theme={null}
      import { OpenAI } from "openai";

      const openai = new OpenAI({
        apiKey: process.env.OPENAI_API_KEY,
      });

      export async function extractNames(text: string): Promise<string[]> {
        const systemPrompt =
          "You are a name extractor. The user will give you text, and you must return a JSON array of names mentioned in the text. Do not include any explanation or formatting.";

        const chatCompletion = await openai.chat.completions.create({
          model: "gpt-4o",
          messages: [
            { role: "system", content: systemPrompt },
            { role: "user", content: text },
          ],
        });

        const responseText = chatCompletion.choices[0].message?.content ?? "[]";
        return JSON.parse(responseText);
      }
      ```
    </CodeGroup>
  </Tab>

  <Tab title="Anthropic">
    <CodeGroup>
      ```python Python theme={null}
      import json
      import os
      import anthropic

      client = anthropic.Anthropic(
          api_key=os.getenv("ANTHROPIC_API_KEY")
      )

      def extract_names(text: str) -> list[str]:
          system_prompt = "You are a name extractor. The user will give you text, and you must return a JSON array of names mentioned in the text. Do not include any explanation or formatting."

          response = client.messages.create(
              model="claude-sonnet-4-20250514",
              max_tokens=1000,
              system=system_prompt,
              messages=[
                  {"role": "user", "content": text}
              ]
          )

          response_text = response.content[0].text
          return json.loads(response_text)
      ```

      ```typescript TypeScript theme={null}
      import Anthropic from "@anthropic-ai/sdk";

      const anthropic = new Anthropic({
        apiKey: process.env.ANTHROPIC_API_KEY,
      });

      export async function extractNames(text: string): Promise<string[]> {
        const systemPrompt =
          "You are a name extractor. The user will give you text, and you must return a JSON array of names mentioned in the text. Do not include any explanation or formatting.";

        const message = await anthropic.messages.create({
          model: "claude-sonnet-4-20250514",
          max_tokens: 1000,
          system: systemPrompt,
          messages: [{ role: "user", content: text }],
        });

        const responseText =
          message.content[0]?.type === "text" ? message.content[0].text : "[]";
        return JSON.parse(responseText);
      }
      ```
    </CodeGroup>
  </Tab>
</Tabs>

Building with AI allows new type of work to be done by software. LLMs are capable of understanding abstract ideas and take action. Given access to retrieval systems and tools, LLMs can operate on tasks autonomously in ways that wasn't possible with classical software.
