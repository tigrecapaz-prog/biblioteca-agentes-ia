<!-- Convertido desde: Graph-Based Agentic AI with LangGraph.pdf (25 páginas) -->

# Graph-Based Agentic AI with LangGraph: Workflow Pathways for Long-Running Stateful Business Processes 

### Daniel Pearson 

Dhillon School of Business, University of Lethbridge Lethbridge, Alberta, Canada 

Sidney Shapiro 

Dhillon School of Business, University of Lethbridge Lethbridge, Alberta, Canada 

Emiliano Sebastian Gonzalez Venegas Universidad de Guadalajara Guadalajara, Jalisco, Mexico 

### Sanad Al-Khatib 

Al Hussein Technical University Amman, Jordan 

Aurora Pinzón Arzola Universidad de Guanajuato León, Guanajuato, Mexico 

#### **Abstract** 

This paper is a practitioner guide to graph-based workflow pathways for long-running, stateful, multi-step generative AI systems in business processes. Rather than treating LangGraph, a low-level orchestration framework for stateful agents, as a model-quality benchmark target, we present three executable recipes—SQL analytics with repair loops, agentic retrieval-augmented generation with evidence gating, and human-in-the-loop policy review with interrupt and checkpoint recovery—to show how typed state, conditional routing, deterministic tools, retries, interrupts, checkpoints, and traces fit together. LangGraph is positioned by workflow-complexity fit, not as a universal default: simpler ReAct-style or plain SDK loops may be better for 

1 

basic tool use, schema-first tools for structured extraction and validation, and DSPy when prompt or program optimization is the main goal. Each recipe explains when LangGraph is worth the extra structure and which implementation patterns make routes, pauses, and audit trails explicit product behavior rather than hidden prompt logic. 

## **1 Introduction** 

Consider a policy-review assistant used inside a business process. A user asks whether a high-risk employment action is allowed. A simple LLM call can draft an answer, but it cannot by itself enforce the process: gather policy passages, score risk, pause for human review, persist the pending state, resume after approval, apply reviewer feedback, and leave a decision record. LangGraph is useful when those steps are not incidental implementation details but part of the product contract. 

LangGraph is a low-level orchestration framework for building, managing, and deploying long-running stateful agents and workflows [7]. It is not itself a language model, a prompt library, or an end-to-end product agent. Instead, it supplies the control-plane primitives—typed shared state, graph nodes and edges, conditional routing, durable checkpoints, and interrupt/resume—that turn multi-step LLM applications into inspectable process graphs. In that sense it sits below higher-level agent packages: developers keep ownership of tools, prompts, and domain logic, while LangGraph makes the workflow structure explicit. 

What LangGraph does in practice is make durable execution and governance first-class. Workflows can persist through failures and pauses and resume from the last checkpoint; humans can inspect or modify state at interrupt points; typed working state carries intermediate artifacts across nodes; and route history supports debugging and audit rather than leaving control flow only in model prose. Separate long-lived memory stores are supported by the framework but are outside the three recipes exercised here. Those properties matter when tool use, retries, branching, persistent state, and approval gates are part of the product contract rather than incidental implementation detail. 

In the policy-review example above, that contract becomes a state graph: a typed state object, nodes such as `draft_decision` and `risk_score` , conditional edges to `finalize_decision` or `interrupt_for_review` , and a checkpointer so an interrupted thread can resume later. Use LangGraph when the application needs durable state across steps, visible branch decisions, repair paths after failure, human review gates, or audit trails. Do not start with 

2 

LangGraph when the task is a single prompt, one tool call, simple structured extraction, or primarily a prompt-optimization problem. In those cases, a plain SDK or ReAct-style loop, a schema-first agent, or DSPy is usually clearer (Table 2). This paper is a pathway guide: it explains how to assemble common business-process patterns as executable LangGraph workflows and when the graph abstraction is worth using. 

The paper deliberately avoids treating LangGraph as a model-quality contest. The useful question is not whether a graph makes an LLM smarter; it is whether a graph makes a workflow easier to inspect, repair, pause, resume, and govern. We therefore focus on recipes for three recurring pathways: SQL analytics, agentic retrieval-augmented generation (RAG), and human-in-the-loop (HITL) policy review. 

What this guide provides is a decision guide that organizes when to use LangGraph versus a plain SDK/ReAct loop, a schema-first agent, or DSPy (Table 2); three concrete LangGraph recipes that illustrate SQL repair, evidence-aware RAG, and checkpointed HITL review; code patterns that package typed state, node boundaries, conditional routing, retries, interrupts, and checkpoints; and trade-off guidance that shows where graph orchestration adds value and where it adds unnecessary complexity. 

## **2 When LangGraph Fits** 

The first design decision is whether the problem is actually a workflow problem. LangGraph is usually justified when at least one of the following holds: the process can pause and resume later, especially for human review or longrunning work; the next step depends on explicit state such as risk level, validation status, evidence quality, or retry count; failure should route to a repair path rather than simply returning an error; the team needs a trace of which route was taken and why; or multiple tools or model calls must share a durable state object. 

LangGraph is usually unnecessary when the task is a short linear call: prompt, tool call, structured response, done. Avoid it as a first choice when the workflow has no branch and no durable state, human approval happens outside the system and never resumes inside the graph, the team only needs final inputs and outputs in logs rather than route history, or a single retry wrapper around one model call would solve the failure mode. In those cases, graph structure adds concepts—state schemas, builders, route functions, checkpointers—without clearer product behavior. The recipe question should therefore be: _what state must survive, what decisions must be explicit,_ 

3 

_and what failures need a route?_ 

### **2.1 Decision flow** 



<!-- Start of picture text -->
Does state sur- No Plain SDK or<br>vive across steps? schema-first agent<br>Yes<br>Does the next step depend No Keep state in application<br>on explicit branches? code; graph may be overkill<br>Yes<br>Does the process pause No Conditional graph + typed<br>for human review? state (no checkpointer)<br>Yes<br>LangGraph with<br>interrupt()<br>+ checkpointer<br><!-- End of picture text -->

The figure above is intentionally minimal. Repair routes after validation or retrieval failure and audit requirements for route history also favor a conditional graph even when human review is absent; Table 1 covers those cases. 

Table 1 makes the decision concrete by pairing common workflow requirements with the LangGraph mechanism that addresses them and the simpler case where a graph is probably unnecessary. 

### **2.2 Alternatives at a glance** 

LangGraph should not be treated as a universal replacement for every LLM application framework. Table 2 summarizes where simpler approaches may fit better. A plain SDK or ReAct-style loop is often sufficient for basic tool use when durable checkpoints and human approval are unnecessary [19]. Schema-first systems are often a better fit for structured extraction and 

4 

Table 1: Decision table for when to use LangGraph. 

|Use LangGraph when|Why LangGraph helps|Use something sim-<br>pler when|
|---|---|---|
|The<br>workflow<br>must<br>pause<br>and<br>resume,<br>especially<br>for<br>human<br>review or background<br>work|Checkpointers and interrupts<br>preserve state across a re-<br>view, delay, failure, or process<br>restart|Approval<br>happens<br>entirely outside the<br>application<br>and<br>no<br>in-graph<br>resume<br>is<br>needed|
|The next step depends<br>on explicit state such<br>as risk, evidence qual-<br>ity,<br>validation status,<br>or retry count|Conditional edges make route<br>decisions inspectable instead<br>of hiding them in prompt text<br>or nested application logic|The process is a short<br>linear<br>call<br>with<br>no<br>meaningful branch|
|Failures require repair<br>routes rather than a<br>single error response|Retry budgets,<br>error state,<br>and repair nodes give failures<br>a controlled path back into<br>the workflow|A simple retry wrap-<br>per around one model<br>or tool call solves the<br>failure mode|
|The<br>team<br>needs<br>au-<br>ditability<br>for<br>which<br>branch ran and why|Node boundaries and shared<br>state create a traceable deci-<br>sion record for debugging, re-<br>view, or compliance|Final inputs and out-<br>puts are enough for<br>the operational log|
|Multiple<br>model/tool<br>calls must coordinate<br>through shared durable<br>state|A typed state object keeps in-<br>termediate artifacts, route de-<br>cisions, and final outputs ex-<br>plicit across nodes|The<br>task<br>is<br>pri-<br>marily<br>structured<br>extraction,<br>schema<br>validation,<br>or<br>prompt/program<br>optimization|



5 

validation-heavy tasks [4, 3, 12]. DSPy is often a better fit when the primary goal is metric-guided prompt or program optimization [6, 10]. LangGraph’s APIs are most relevant when the application needs explicit state management, branching control, recovery from failure, human intervention, and durable workflow state [7]; agent and memory surveys motivate why those needs recur [17, 21]. 

Table 2: Alternatives to LangGraph by problem class. This is a selection guide, not an empirical ranking of frameworks. 

|Alternative|Better case than LangGraph|Research support|
|---|---|---|
|Plain SDK / simple<br>ReAct loop|Simple tool use or question an-<br>swering without durable check-<br>points, graph state, or human<br>approval|Lightweight reason–act loops<br>can<br>work<br>with<br>prompting<br>alone [19].|
|Schema-first<br>tools|Structured<br>extraction,<br>JSON|Schema compliance is a ma-|
|(e.g.<br>PydanticAI-<br>style validation)|output,<br>form<br>filling,<br>and<br>validation-heavy tasks|jor<br>task<br>class<br>[4];<br>scien-<br>tific extraction produces use-<br>ful<br>structured<br>records<br>[3];<br>schema-first agents empha-<br>size typed validation [12].|
|DSPy|When<br>the<br>main<br>problem<br>is<br>prompt/program<br>optimization<br>rather than workflow orchestra-<br>tion|Metric-guided compilation of<br>LM pipelines [6];<br>MIPRO<br>optimizes<br>instructions<br>and<br>demonstrations<br>for<br>multi-<br>stage programs [10].|
|LangGraph|Long-running<br>or<br>branching<br>workflows<br>with<br>typed<br>state,<br>checkpoints, retries, and human<br>review|Graph<br>APIs<br>for<br>stateful<br>multi-actor apps [7]; agent<br>surveys motivate planning,<br>tools,<br>and<br>structure<br>[17];<br>memory<br>surveys<br>motivate<br>persistent state [21]; reflec-<br>tion architectures motivate<br>iterative recovery [14].|



## **3 Graph Anatomy and Repository Layout** 

LangGraph models long-running stateful workflows as `StateGraph` objects with nodes, edges, conditional routing, subgraphs, and optional checkpointers for durable execution [7]. A developer moves control flow out of informal application code and into an inspectable graph: state is passed between nodes, edge functions decide the next step, and checkpoints can persist execution across failures, pauses, and human review. 

6 

### **3.1 Core recipe parts** 

A LangGraph recipe has four core parts, plus an optional design concern for auditability. **Typed state** is the durable record passed through the workflow, including user input, intermediate artifacts, route decisions, retry counts, and final outputs. **Nodes** are small functions that do one step, such as retrieving documents, validating SQL, scoring risk, or requesting review. **Conditional edges** are routing functions that turn state into the next step, such as `execute` , `repair` , `retrieve_again` , `interrupt` , or `finalize` . **Persistence** is a checkpointer when the workflow must survive a pause, process restart, approval delay, or background job boundary. A useful design concern, but not a separate runtime primitive claimed as exercised here, is keeping enough structured state and route history to reconstruct what happened after the fact. 

Table 3 summarizes how the three recipes in this paper instantiate those parts. Section 5 gives the code shape for branches, retry loops, interrupt points, and checkpoint/resume behavior. 

Table 3: Workflow <u>pathway</u> recipe summary. 

|Pathway|Nodes|Why graph it?|
|---|---|---|
|SQL analytics|Schema lookup, SQL gener-<br>ation, validation, execution,<br>summary|Validation<br>and<br>execution<br>errors need explicit repair<br>routes|
|Agentic RAG|Question analysis, retrieval,<br>document<br>grading,<br>answer<br>generation, citation verifica-<br>tion|Evidence quality should de-<br>cide whether to answer, re-<br>trieve again, or clarify|
|HITL policy re-<br>view|Draft, risk score, interrupt,<br>feedback, finalize|High-risk<br>decisions<br>need<br>durable human review and<br>resumable state|



### **3.2 Use cases and pattern coverage** 

LangGraph is used in production-oriented LLM systems where workflows span multiple steps, tools, and approval gates. Table 4 summarizes representative use cases, the graph patterns they imply, and whether each pattern is exercised by the executable pathway examples. Rows marked _No_ or _Partial_ name adjacent patterns—customer support, multi-agent research, and session-spanning business-process management—that this guide references but does not implement as full recipes (Section 9). 

7 

Table 4: Representative LangGraph use cases and recipe coverage. 

|Use case|Typical graph pattern|Pathway example|Exercised|
|---|---|---|---|
|SQL analytics|Generate–validate–<br>execute–repair loop|SQL analytics|Yes|
|Agentic RAG|Conditional<br>retrieve–grade–answer|Agentic RAG|Yes|
|Policy /|Draft–risk|HITL policy|Yes|
|compliance<br>review|score–interrupt–finalize|review||
|Customer|Classify–retrieve–draft–|—|No|
|support|escalate|||
|Multi-agent<br>research|Supervisor–worker<br>subgraphs|—|No|
|Long-running<br>BPM|Durable checkpoints<br>across sessions|Partial (HITL)|Partial|



**SQL analytics agents** map naturally to cyclic graphs: schema lookup, generation, validation, execution, and repair loops [20]. **Agentic RAG** requires conditional retrieval, evidence grading, and refusal or retry when support is weak [8]; ReAct-style loops motivate interleaving retrieval and generation without requiring a durable graph [19]. **Human-in-the-loop policy review** requires durable interrupts, reviewer feedback, and resumable execution—a primary motivation for checkpointed graph state [7]. 

Design patterns recurring across these cases include: (1) shared typed state passed between nodes; (2) conditional edges for retry and escalation; (3) tool nodes with deterministic backends; and (4) interrupt nodes for external review. The examples implement patterns (1)–(3) in all three workflows and pattern (4) in the HITL workflow. 

### **3.3 Repository layout** 

The repository keeps each pathway small enough to inspect. Each workflow has a `graph.py` file for LangGraph structure and a `logic.py` file for domain logic. This separation is important: the graph should express routing and state transitions; the logic file should contain SQL validation, retrieval scoring, policy checks, and other ordinary application behavior. 

The examples can run with mock model responses for repeatable local development or with live providers for integration testing. That execution harness is secondary to the paper. Its purpose is to make the recipes runnable, not to rank frameworks. 

8 

The most important implementation constraint is to keep node boundaries stable. Good node boundaries correspond to product events such as schema lookup, SQL validation, retrieval, document grading, risk scoring, and interruption for review. If a step would be useful in an audit log, a retry rule, or a dashboard, it is a candidate graph node. 

## **4 Three Pathway Recipes** 

This section gives the recipes directly. Table 5 is a recipe map, not a performance table: it summarizes the state, routes, and stop conditions that define each pathway. 

Table 5: Recipe cards for the three LangGraph <u>pathways.</u> 

|Pathway|Key state fields|Critical routes|LangGraph<br>justified<br>when|
|---|---|---|---|
|SQL analytics|`sql`,<br>`error`,<br>`attempts`, `rows`|Validation: retry or ex-<br>ecute; execution: retry<br>or summarize|Repair loops and au-<br>ditability matter|
|Agentic RAG|`evidence_grade`,<br>`citations`, `retries`|Grade: retry or gener-<br>ate; verify: retry or fi-<br>nalize|Evidence<br>gating<br>is<br>product behavior|
|HITL review|`risk_level`,<br>`approved`,<br>`decision_record`|Risk: interrupt or final-<br>ize|Durable human gate<br>is required|



Figure 1 gives the same recipes as route sketches: each row shows the ordinary forward path and the decision point that makes the workflow worth graphing. 

### **4.1 SQL analytics repair loop** 

**Problem fit.** Use this recipe when natural-language database queries need a controlled repair path: validation errors and execution failures should route back to generation until a retry budget is exhausted or a valid result can be summarized. 

**State schema.** `SQLState` carries the question and schema; generated SQL, errors, and attempt count; result columns and rows; and the final answer and status. 

**Node sequence.** Schema lookup leads to SQL generation and validation. A conditional route then selects query execution, retry, business summary, or failure. 

9 



<!-- Start of picture text -->
SQL Schema Generate Validate valid Execute Business<br>repair lookup SQL / repair query summary<br>error retry<br>Agentic Analyze Retrieve Grade sufficient Generate Verify /<br>RAG question evidence answer finalize<br>weak retry/refuse<br>HITL Draft high risk Interrupt Apply Decision<br>Score risk<br>review decision for review feedback record<br><!-- End of picture text -->

Figure 1: High-level route sketches for the three LangGraph pathway recipes. The HITL row omits the low-risk finalize shortcut for space; see Figure 2. The graph abstraction matters where validation errors, weak evidence, or human-review risk should determine the next step explicitly. 

**Routing rules.** After validation, `route_after_validation` returns `execute` when `error` is empty, `retry` when attempts remain, otherwise `fail` . After execution, `route_after_execution` returns `summarize` , `retry` , or `fail` using the same pattern. 

**Worked example (** `sql_tool_failure` **).** Input: “What is total revenue by region?” The graph looks up schema, generates SQL, and hits a validation or execution error on the first attempt. State records the error and increments `attempts` . The conditional edge routes to `sql_generation` again with the error message as repair context. On a successful execution, the graph routes to `business_summary` and terminates with `status=completed` . 

```
schema_lookup -> sql_generation -> sql_validation
```

- `|-- error + attempts left --> sql_generation (retry)` 

- `|-- error + budget exhausted --> fail` 

- `|-- valid SQL --> query_execution` 

   - `|-- execution error + attempts left --> sql_generation` 

   - `|-- success --> business_summary -> END` 

**When not to use.** Prefer a plain SDK chain when the query is never repaired, never audited, and failures can return a single error response (Table 2). Prefer a schema-first agent when the bottleneck is typed SQL or result validation without a multi-step recovery graph. 

### **4.2 Agentic RAG evidence loop** 

**Problem fit.** Use this recipe when retrieval quality should determine whether the workflow answers, retrieves again, asks for clarification, or 

10 

refuses. Weak evidence should be a route, not a hidden prompt instruction. 

**State schema.** `RAGState` carries the question and retrieval decision; retrieved documents and their evidence grade; the answer and citations; and retry and status fields. 

**Node sequence.** `question_analysis` _→_ retrieve or generate _→_ `grade_documents` _→_ `generate_answer` _→_ `verify_citations` _→_ `finalize` or `retry_or_clarify` . 

**Routing rules.** `route_after_grade` sends weak evidence back through retrieval while retries remain. Once that budget is exhausted, generation produces an explicit insufficiency response, and citation verification leads to a failed final status rather than a supported answer. `route_after_verify` likewise retries failed citation checks only while its retry budget allows. 

**Worked example (** `rag_weak_evidence` **).** Input: “What is the policy on xyz123?” Retrieval returns low-quality documents, `evidence_grade` is `weak` , and the graph routes to `retry_or_clarify` . After retries are exhausted, the workflow terminates with `status=failed` rather than fabricating a supported answer. That terminal failure is correct pathway behavior, not a system crash. 

```
question_analysis -> retrieve -> grade_documents
```

- `|-- weak evidence + retries left --> retry_or_clarify -> retrieve` 

- `|-- otherwise --> generate_answer -> verify_citations` 

   - `|-- bad citations + retries left --> retry_or_clarify` 

   - `|-- supported answer --> finalize -> END` 

   - `|-- unsupported --> finalize (failed) -> END` 

**When not to use.** Prefer a plain SDK or ReAct-style retrieve-thenanswer loop when evidence gating, citation verification, and retry semantics are not product requirements (Table 2). Schema-first tools help if the output must be a typed record, but they do not by themselves enforce weak-evidence routes. 

### **4.3 HITL policy review with interrupt and checkpoint** 

**Problem fit.** Use this recipe when a process must pause for a human decision and resume later with the same state. High-risk policy questions are the clearest case: the workflow should stop at a review boundary, wait for approval, and continue only after reviewer input is recorded. 

**State schema.** `ReviewState` carries the draft answer, risk level, and policy passages; approval and reviewer feedback; and the final answer, decision record, and status. 

11 

**Node sequence.** `draft_decision` _→_ `risk_score` _→_ conditional route _→_ `interrupt_for_review` or `finalize_decision` . When review is required, the graph pauses at `interrupt()` , resumes with reviewer input, applies feedback, and finalizes a decision record. 



<!-- Start of picture text -->
Finalize low-<br>risk decision<br>No<br>Draft decision High risk?<br>Yes<br>Apply Finalize<br>Interrupt for<br>reviewer decision<br>human review resume<br>feedback record<br><!-- End of picture text -->

Figure 2: HITL interrupt/resume route. The graph pauses only on high-risk state, exposes the draft and evidence to a reviewer, and resumes from the checkpoint after reviewer feedback is supplied. 

**Routing rules.** `route_after_risk` routes to `interrupt_for_review` when `risk_level` is `high` , `force_human_review` is set, or the task requires escalation. 

**Worked example (** `hitl_high_risk` **).** Input: “Can we terminate an employee immediately for expense fraud?” The graph drafts an answer, scores risk as high, and routes to `interrupt_for_review` . The interrupt payload exposes `draft_answer` , `risk_level` , and `policy_passages` to the reviewer. Execution pauses until `Command(resume={...})` supplies approval and feedback. The graph then applies feedback, finalizes the decision, and writes a structured `decision_record` . 

```
draft_decision -> risk_score
```

- `|-- low risk --> finalize_decision -> END` 

- `|-- high risk --> interrupt_for_review (pause) resume(reviewer_input) -> apply_feedback ->` 

   - _�→_ `finalize_decision -> END` 

**Design warnings.** Removing the checkpointer breaks durable pause/resume: a high-risk case cannot complete after interruption because there is no persisted thread state. Removing the review gate can leave `status=completed` while the decision record no longer matches what a reviewer would have approved. Both variants show why checkpointing and explicit review routes are part of the recipe, not optional polish. 

**When not to use.** If human approval is handled entirely outside the workflow and the process never resumes inside the graph, an ordinary queue 

12 

or ticket system is usually simpler than a checkpointed interrupt (Table 2). Schema-first validation and DSPy-style prompt optimization do not substitute for durable pause/resume: interrupt plus checkpointer is the justified LangGraph cell for this pathway. 

## **5 Python Workflow Examples** 

This section gives compact Python examples for the three recurring pathways. The examples are shortened from the repository implementations, but they keep the important LangGraph structure: typed state, nodes, conditional edges, and termination routes. 

### **5.1 SQL analytics: validate, repair, execute** 

**Context.** A business user asks a natural-language analytics question. The workflow should generate SQL, validate it, execute it, and repair failures rather than returning the first broken query. 

```
class SQLState(TypedDict):
    question: str
    schema: str
    sql: str
    error: str
    attempts: int
    rows: list[list]
    final_answer: str
    status: str
```

```
builder = StateGraph(SQLState)
builder.add_node("schema_lookup", schema_lookup)
builder.add_node("sql_generation", sql_generation)
builder.add_node("sql_validation", sql_validation)
builder.add_node("query_execution", query_execution)
builder.add_node("business_summary", business_summary)
builder.add_node("fail", fail)
```

```
builder.add_edge(START, "schema_lookup")
builder.add_edge("schema_lookup", "sql_generation")
builder.add_edge("sql_generation", "sql_validation")
builder.add_conditional_edges(
    "sql_validation",
    route_after_validation,
    {"execute": "query_execution",
```

13 

```
     "retry": "sql_generation",
     "fail": "fail"},
)
builder.add_conditional_edges(
    "query_execution",
    route_after_execution,
    {"summarize": "business_summary",
     "retry": "sql_generation",
     "fail": "fail"},
)
builder.add_edge("business_summary", END)
builder.add_edge("fail", END)
graph = builder.compile()
```

**Discussion.** This is a good LangGraph fit because validation and execution errors are not ordinary exceptions; they are workflow states. The graph makes the repair path explicit: a validation error routes to `sql_generation` , a successful query routes to `business_summary` , and exhausted retries route to `fail` . If the application only needs one generated query and can return errors directly, this graph is unnecessary ceremony. 

### **5.2 Agentic RAG: retrieve, grade, verify citations** 

**Context.** A RAG assistant should not answer when evidence is weak or citations fail verification. Retrieval quality should control the route through the workflow. 

```
class RAGState(TypedDict):
    question: str
    needs_retrieval: bool
    retrieved_docs: list[dict]
    evidence_grade: str
    answer: str
    citations: list[str]
    retries: int
    status: str
builder = StateGraph(RAGState)
builder.add_node("question_analysis", question_analysis)
builder.add_node("retrieve", retrieve)
builder.add_node("grade_documents", grade_documents)
builder.add_node("generate_answer", generate_answer)
builder.add_node("verify_citations", verify_citations)
builder.add_node("retry_or_clarify", retry_or_clarify)
```

14 

```
builder.add_node("finalize", finalize)
builder.add_edge(START, "question_analysis")
builder.add_conditional_edges(
    "question_analysis",
    route_after_analysis,
    {"retrieve": "retrieve", "generate": "generate_answer"},
)
builder.add_edge("retrieve", "grade_documents")
builder.add_conditional_edges(
    "grade_documents",
    route_after_grade,
    {"generate": "generate_answer", "retry": "retry_or_clarify"},
)
builder.add_edge("retry_or_clarify", "retrieve")
builder.add_edge("generate_answer", "verify_citations")
builder.add_conditional_edges(
    "verify_citations",
    route_after_verify,
    {"finalize": "finalize", "retry": "retry_or_clarify"},
)
builder.add_edge("finalize", END)
graph = builder.compile()
```

**Discussion.** The important design move is treating evidence quality as state. Weak evidence or bad citations should not be buried in a prompt instruction such as “only answer if supported.” They should become route labels that can be tested, traced, and changed. LangGraph is useful when the product must distinguish `finalize` , `retry` , and `clarify` ; a simpler RAG chain is enough when every query follows one retrieve-generate path. 

### **5.3 HITL policy review: interrupt, resume, checkpoint** 

**Context.** A policy workflow drafts an answer, scores risk, and pauses for human review when the decision is high risk. The process must resume later with the same state and record the reviewer input. 

```
class ReviewState(TypedDict):
    question: str
    policy_passages: list[dict]
    draft_answer: str
    risk_level: str
    approved: bool
    reviewer_feedback: str
```

15 

```
final_answer: str
decision_record: str
status: str
```

```
def interrupt_for_review(state: ReviewState) -> dict:
    reviewer = interrupt({
        "draft_answer": state["draft_answer"],
        "risk_level": state["risk_level"],
        "policy_passages": state["policy_passages"],
    })
    return {
        "approved": reviewer.get("approved", False),
        "reviewer_feedback": reviewer.get("feedback", ""),
    }
builder = StateGraph(ReviewState)
builder.add_node("draft_decision", draft_decision)
builder.add_node("risk_score", risk_score)
builder.add_node("interrupt_for_review", interrupt_for_review)
builder.add_node("apply_feedback", apply_feedback)
builder.add_node("finalize_decision", finalize_decision)
builder.add_edge(START, "draft_decision")
builder.add_edge("draft_decision", "risk_score")
builder.add_conditional_edges(
    "risk_score",
    route_after_risk,
    {"interrupt_for_review": "interrupt_for_review",
     "finalize_decision": "finalize_decision"},
)
builder.add_edge("interrupt_for_review", "apply_feedback")
builder.add_edge("apply_feedback", "finalize_decision")
builder.add_edge("finalize_decision", END)
graph = builder.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": case["task_id"]}}
graph.invoke(initial_state, config)  # pauses at interrupt()
graph.invoke(Command(resume=reviewer_input), config)
```

**Discussion.** This is the clearest case for LangGraph. The interrupt is not just a callback; it is a durable workflow boundary. The checkpointer preserves the thread so the graph can resume after review without reconstructing state from logs or a ticketing system. `InMemorySaver()` is appropriate for local tests; production HITL should use a durable checkpointer (SQLite, Postgres, or equivalent) so `thread_id` state survives process restarts and delayed review. If approval happens outside the application and no graph 

16 

state needs to resume, an ordinary queue is probably simpler. 

### **5.4 Route functions should stay small** 

Across all three examples, route functions should read state and return small labels. 

```
def route_after_validation(state):
    if not state["error"]:
        return "execute"
    if state["attempts"] <= retry_limit():
        return "retry"
    return "fail"
```

```
def route_after_grade(state):
    if state["evidence_grade"] == "weak":
        if state["retries"] < retry_limit():
            return "retry"
```

`# Generate an insufficiency response; verification then` _�→_ `fails closed. return "generate"` 

```
def route_after_risk(state):
```

```
if state["risk_level"] == "high" or
```

_�→_ `state.get("force_human_review"): return "interrupt_for_review" return "finalize_decision"` 

Keeping routes small is what makes the graph inspectable. The model may draft content, but application state decides whether the workflow retries, escalates, fails closed, or finalizes. 

## **6 Trade-offs and Testing** 

**Complexity.** LangGraph adds concepts: state schemas, graph builders, route functions, checkpointers, and invocation configuration. That overhead is worthwhile only when those concepts map to real product needs. **Explicit routing.** The main benefit is not better prose from the model. It is the ability to say which branch ran, why it ran, and what state caused the next step. This matters for repair loops, compliance review, and operational debugging. 

17 

**Durable pauses.** HITL workflows are the clearest case for LangGraph. An interrupt with a checkpointer gives a concrete place to stop, hand state to a reviewer, and resume without rebuilding the process from scratch. 

**Checkpointers.** The HITL example compiles with `InMemorySaver()` for local tests. That suffices when the graph, reviewer, and resume call run in one process during development. Production HITL and background jobs need a durable checkpointer backed by SQLite, Postgres, or another store so `thread_id` state survives restarts and delayed review. The SQL and RAG recipes omit checkpointers because they terminate in one session; add one only when the same pathway must pause or resume across process boundaries. 

**Audit traces.** Auditable workflows should persist route-relevant fields in typed state—for example `attempts` , `evidence_grade` , `risk_level` , `status` , and structured outputs such as `decision_record` —rather than relying on model prose alone. Node boundaries then double as trace events: each transition updates fields a test or log can inspect without re-running the LLM. 

**Retry and escalation choices.** Immediate retries are appropriate when the failure message is useful input for the next attempt. Clarification routes are better than hallucinated final answers when evidence is weak. Escalation routes should fire when risk, policy, or confidence crosses a threshold. Fail-closed terminations are preferable to unsupported answers when the workflow cannot justify a response. 

**Testing.** Recipe tests should assert route behavior and state transitions, not answer quality alone. For example, a contract test might assert `route_after_validation(state) == "retry"` when `error` is set and `attempts` remain, or that a resumed HITL thread preserves `draft_answer` while updating `reviewer_feedback` . Broader expectations: bad SQL should route to `retry` until the retry budget is exhausted; weak evidence should not reach `finalize` with a supported answer; high-risk policy decisions should reach `interrupt_for_review` ; and resumed HITL cases should preserve thread state and produce a `decision_record` . The repository uses small fixture cases for these contract checks. They verify workflow behavior without turning the paper into a benchmark report. 

**Avoiding overuse.** If a workflow has no branch, no durable state, no retry semantics, no human pause, and no audit requirement, LangGraph is probably not the right first abstraction. 

18 

## **7 Related Work** 

**Graph-based agent orchestration.** LangGraph provides a concrete API for representing LLM workflows as stateful graphs with checkpointing and human interrupts [7]. The broader pattern—durable control flow with shared state—is not exclusive to one library. Multi-agent conversation frameworks such as AutoGen [18] and role-based crew orchestrators such as CrewAI [2] address overlapping agent-coordination needs, often with less explicit checkpointing. Durable workflow engines such as Temporal [15] provide longrunning execution, retries, and human tasks that can wrap LLM steps at the infrastructure layer. This paper uses LangGraph as the concrete programming surface for recipes while treating the underlying pattern as transferable. Prior work on ReAct-style reasoning and acting [19] and Toolformer-style tool use [13] shows that lightweight tool-using loops can succeed without durable graph orchestration; persistence and branching then remain implicit in application code. Agent and memory surveys motivate planning, tools, evaluation, and persistent state as recurring design needs for long-horizon agents [17, 21]. Reflexion and generative-agent architectures likewise motivate memory, reflection, and long-horizon state as first-class concerns [14, 11]. This paper treats those ideas as engineering patterns: when control flow is itself a product artifact, a graph makes the routes inspectable. 

**Retrieval-augmented generation.** RAG pipelines combine retrieval, generation, and verification stages [8]. Agentic variants add conditional retrieval and self-correction loops. Our agentic RAG recipe follows that pattern by grading evidence and refusing to finalize unsupported answers. Public retrieval benchmarks such as BEIR are useful references for the problem class [16], but this paper focuses on the routing recipe rather than benchmark scores. 

**Text-to-SQL agents.** Semantic parsing benchmarks such as WikiSQL, Spider, and BIRD illustrate natural-language database querying under different schema and realism assumptions [22, 20, 9]. Our SQL pathway uses the same problem shape—generate, validate, execute, repair—as a reusable business-analytics recipe rather than as a leaderboard entry. 

**Policy and legal reasoning.** LegalBench provides a public multi-task benchmark for legal reasoning, including privacy-policy question answering [5]. We use that domain as motivation for the HITL policy-review recipe: escalation, evidence support, and decision-record completeness are workflow requirements even when the system is not offering legal advice. 

**Programmatic LLM workflows.** The alternatives in Table 2 map to distinct problem classes rather than a single winner. Plain ReAct-style 

19 

loops are often sufficient for simple tool use [19]. Schema-first stacks are often a better fit when the dominant need is typed or constrained output: JSON Schema benchmarks measure schema compliance [4], scientific extraction work shows structured records such as JSON objects from text [3], and PydanticAI-style agents emphasize validation [12]. Agno-style wrappers similarly emphasize role workflows [1]. DSPy targets metric-guided compilation of LM programs [6], with MIPRO optimizing instructions and demonstrations across multi-stage pipelines [10]. Those approaches are complementary to LangGraph: they are often the better first choice for linear, schemacentric, or optimization-centric tasks. LangGraph’s APIs for durable state, review gates, and auditable routing [7] are most relevant when those orchestration properties are product requirements; agent and memory surveys motivate why such properties recur in long-horizon settings [17, 21]. 

## **8 Practical Implications** 

For practitioners designing a workflow pathway, the guidance is a decision tree rather than a single recommendation (Table 2): 

1. **Start with workflow requirements.** Write down the state that must survive, the route decisions that matter, and the failure paths users expect. 

2. **Use a plain SDK first for linear work.** If the process is prompt, maybe one tool, then response, keep it simple. 

3. **Prefer schema-first when the bottleneck is typed or validated output.** Structured extraction, JSON forms, and record validation often need schemas more than graphs. 

4. **Prefer DSPy when the bottleneck is optimizing prompts or programs across examples.** Metric-guided instruction and demonstration search is a different problem from durable orchestration. 

5. **Move to LangGraph when routes become product behavior.** Validation failure, weak evidence, review escalation, and retry exhaustion are routes worth making explicit. 

6. **Add checkpointing only when pause/resume is real.** Checkpointers are most valuable for HITL review, background jobs, and long-running processes. 

20 

7. **Treat traces as part of the interface.** The graph should make it possible to reconstruct what happened without reading model prose. 

Organizations already standardized on other agent layers can still use LangGraph selectively for subgraphs that require durable HITL state, visible routing, or compliance traces. 

## **9 Scope and Availability** 

This paper is a recipe and design guide, not an empirical benchmark. It does not estimate production accuracy, latency, cost, or model quality. The examples are intended to show where graph orchestration changes the engineering shape of an application. 

### **9.1 Availability** 

The reference implementation needed to run the three recipes is included with this arXiv version as ancillary material under `anc/` . It contains the LangGraph package source, prompts, small fixture datasets, and three focused workflow tests. It excludes live credentials and the legacy benchmarkresult archive because neither is needed to exercise the pathway examples. Appendix A gives the local commands. 

### **9.2 Limitations** 

Three executable recipes cover SQL repair, agentic RAG, and HITL policy review (Table 4). They deliberately omit multi-agent supervisor–worker subgraphs, customer-support escalation playbooks, and cross-session memory stores; those appear in Table 4 as adjacent use cases rather than demonstrated pathways. The code examples use typed in-graph state and, for HITL, an in-memory checkpointer suitable for local development; production deployments should swap in a durable checkpointer (for example SQLite or Postgres) when pause/resume must survive process restarts. We do not evaluate streaming UX, observability backends, deployment topology, or operational cost. Schema-first validation and DSPy-style prompt optimization can complement LangGraph inside individual nodes; combining stacks is noted in Section 8 but not shown as a fourth recipe. 

21 

## **10 Conclusion** 

We presented three executable LangGraph workflow pathways for longrunning business processes: SQL analytics with repair loops, agentic RAG with evidence loops, and HITL policy review with interrupt/checkpoint recovery. The point is not that LangGraph improves model quality. The point is that graph orchestration gives developers explicit places to store state, route failures, pause for review, resume after interruption, and explain what happened. LangGraph is not a universal replacement for every LLM application stack. Choose by problem class: a plain SDK or ReAct-style loop for simple tool use, schema-first tools for structured extraction and validation, DSPy when prompt or program optimization is the main goal, and LangGraph when stateful branching, recovery, human review, and long-running coordination are product requirements. 

## **A Runnable Examples** 

Minimal local setup after downloading and extracting the complete arXiv source package (mock mode; no provider keys): 

```
cd anc
```

```
python3.10 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
export LANGGRAPH_STUDY_MODE=mock
python -m pytest tests/test_recipes.py -q
```

The same fixture IDs used in the pathway recipes are available as case tasks (for example `sql_tool_failure` , `rag_weak_evidence` , and `hitl_high_risk` under `benchmarks/datasets/` ). Happy-path tests above exercise the three graphs; failure and review cases assert repair, refuse/retry, and interrupt/resume routes rather than model quality. 

The three LangGraph pathway implementations are intentionally small and inspectable: SQL analytics in `src/langgraph_study/workflows/sql_ analytics/graph.py` , agentic RAG in `src/langgraph_study/workflows/ agentic_rag/graph.py` , and HITL policy review in `src/langgraph_study/ workflows/hitl_policy_review/graph.py` . 

Each pathway follows the same shape: 

```
builder = StateGraph(TypedState)
builder.add_node("node_name", node_fn)
builder.add_edge(START, "first_node")
```

22 

```
builder.add_conditional_edges("route_node", route_fn, route_map)
builder.add_edge("terminal_node", END)
graph = builder.compile(checkpointer=...)
```

Set `LANGGRAPH_STUDY_MODE=live` (mock/live run mode) and provider API keys to exercise the same recipes with live model providers. 

## **References** 

- [1] Agno. Agno documentation. `https://docs.agno.com/` , 2026. Official documentation, accessed 2026-06-12. 

- [2] CrewAI. Crewai documentation. `https://docs.crewai.com/` , 2024. Official documentation, accessed 2026-07-20. 

- [3] John Dagdelen, Alexander Dunn, Sanghoon Lee, Nicholas Walker, Andrew S. Rosen, Gerbrand Ceder, Kristin A. Persson, and Anubhav Jain. Structured information extraction from scientific text with large language models. _Nature Communications_ , 15(1418), 2024. 

- [4] Saibo Geng, Hudson Cooper, Michał Moskal, Samuel Jenkins, Julian Berman, Nathan Ranchin, Robert West, Eric Horvitz, and Harsha Nori. JSONSchemaBench: A rigorous benchmark of structured outputs for language models, 2025. Also titled “Generating Structured Outputs from Language Models: Benchmark and Studies”. 

- [5] Neel Guha, Julian Nyarko, Daniel E. Ho, Christopher Ré, Adam Chilton, Aditya Narayana, Alex Chohlas-Wood, Austin Peters, Brandon Waldon, Daniel N. Rockmore, Diego Zambrano, Dmitry Talisman, Enam Hoque, Faiz Surani, Frank Fagan, Galit Sarfaty, Gregory M. Dickinson, Haggai Porat, Jason Hegland, Jessica Wu, Joe Nudell, Joel Niklaus, John Nay, Jonathan H. Choi, Kevin Tobia, Margaret Hagan, Megan Ma, Michael Livermore, Nikon Rasumov-Rahe, Nils Holzenberger, Noam Kolt, Peter Henderson, Sean Rehaag, Sharad Goel, Shang Gao, Spencer Williams, Sunny Gandhi, Tom Zur, Varun Iyer, and Zehua Li. Legalbench: A collaboratively built benchmark for measuring legal reasoning in large language models. In _Advances in Neural Information Processing Systems_ , 2023. Datasets and Benchmarks Track. 

- [6] Omar Khattab, Arnav Singhvi, Paridhi Maheshwari, Zhiyuan Zhang, Keshav Santhanam, Sri Vardhamanan, Saiful Haq, Ashutosh Sharma, Thomas T. Joshi, Hanna Moazam, Heather Miller, Matei Zaharia, and 

23 

Christopher Potts. DSPy: Compiling declarative language model calls into state-of-the-art pipelines. In _International Conference on Learning Representations_ , 2024. 

- [7] LangChain. Langgraph: Low-level orchestration framework for building stateful agents. `https://github.com/langchain-ai/langgraph` , 2024. Source repository; documentation at `https://docs.langchain.com/ oss/python/langgraph/overview` . Accessed 2026-07-13. 

- [8] Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, Sebastian Riedel, and Douwe Kiela. Retrievalaugmented generation for knowledge-intensive NLP tasks. _NeurIPS_ , 2020. 

- [9] Jinyang Li, Binyuan Hui, Ge Qu, Jiaxi Yang, Binhua Li, Bowen Li, Bailin Wang, Bowen Qin, Rongyu Cao, Ruiying Geng, et al. Can LLM already serve as a database interface? a BIg bench for largescale database grounded text-to-SQL evaluation. In _Advances in Neural Information Processing Systems_ , 2023. Datasets and Benchmarks Track. 

- [10] Krista Opsahl-Ong, Michael J. Ryan, Josh Purtell, David Broman, Christopher Potts, Matei Zaharia, and Omar Khattab. Optimizing instructions and demonstrations for multi-stage language model programs, 2024. 

- [11] Joon Sung Park, Joseph C. O’Brien, Carrie J. Cai, Meredith Ringel Morris, Percy Liang, and Michael S. Bernstein. Generative agents: Interactive simulacra of human behavior. _UIST_ , 2023. 

- [12] Pydantic. Pydanticai documentation. `https://pydantic.dev/docs/ ai/overview/` , 2026. Official documentation, accessed 2026-06-12. 

- [13] Timo Schick, Jane Dwivedi-Yu, Roberto Dessí, Roberta Raileanu, Maria Lomeli, Eric Hambro, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer: Language models can teach themselves to use tools. _NeurIPS_ , 2023. 

- [14] Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion: Language agents with verbal reinforcement learning. _NeurIPS_ , 2023. 

- [15] Temporal Technologies. Temporal documentation. `https://docs. temporal.io/` , 2024. Official documentation, accessed 2026-07-20. 

24 

- [16] Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych. BEIR: A heterogeneous benchmark for zeroshot evaluation of information retrieval models. _NeurIPS Datasets and Benchmarks_ , 2021. 

- [17] Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang, Hao Yang, Jingsen Zhang, Zhiyuan Chen, Jiakai Tang, Xu Chen, Yankai Lin, Wayne Xin Zhao, Zhewei Wei, and Ji-Rong Wen. A survey on large language model based autonomous agents, 2023. 

- [18] Qingyun Wu, Gagan Bansal, Chi Zhang, Yaron Bekerman, Zheng Zhang, et al. AutoGen: Enabling next-gen LLM applications via multiagent conversation, 2023. 

- [19] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. ReAct: Synergizing reasoning and acting in language models. In _International Conference on Learning Representations_ , 2023. 

- [20] Tao Yu, Rui Zhang, Kai Yang, Michihiro Yasunaga, Dongxu Wang, Zifan Li, James Ma, Irene Li, Qingning Yao, Shanelle Roman, Zilin Zhang, and Dragomir Radev. Spider: A large-scale human-labeled dataset for complex and cross-domain semantic parsing and text-to-SQL task. _EMNLP_ , 2018. 

- [21] Zeyu Zhang, Xiaohe Bo, Chen Ma, Rui Li, Xu Chen, Quanyu Dai, Jieming Zhu, Zhenhua Dong, and Ji-Rong Wen. A survey on the memory mechanism of large language model based agents, 2024. 

- [22] Victor Zhong, Caiming Xiong, and Richard Socher. Seq2SQL: Generating structured queries from natural language using reinforcement learning. _arXiv preprint arXiv:1709.00103_ , 2017. 

25 

