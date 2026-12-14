<!-- Convertido desde: Do User-Authored Permission Policies Improve.pdf (15 páginas) -->

# **Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?** 

## Ting Yan 

### **Abstract** 

AI agents are poised to become a primary interface to digital products, acting across email, files, payments, and personal data. People without professional software backgrounds need understandable, reusable ways to control actions across tools and services. We examine a permission mechanism in which a language model maps tool actions to plain-language consequence categories governed by user-authored “allow”, “ask”, or “never” rules. We ask what is gained and lost when permission decisions are made in advance as reusable rules rather than separately for each action. 

We analyzed 113 participants without professional software backgrounds across three permission conditions: per-action human-inthe-loop approval (HITL), automated per-action review by a model (AUTO), or user-authored consequence policy (POLICY). Participants first judged two examples in each of 4 consequence categories; POLICY participants then set one standing rule per category. All supervised the same 18-action simulated day, including 7 overreach actions. POLICY blocked less overreach than HITL (−20 _._ 1 percentage points, 95% CI [−32 _._ 1 _,_ −8 _._ 1]) and AUTO (−14 _._ 5 percentage points, 95% CI [−25 _._ 8 _,_ −3 _._ 2]), while required-action completion remained high. POLICY lowered runtime prompts from 18.0 to 10.9, but total intervention time was not reliably lower when rule setup was included. 

Exploratory analysis showed that participants chose “ask” for 114 of 140 POLICY rules, returning most overreach actions to runtime. Of the 148 overreach actions executed in POLICY, 133 followed human approval and 15 ran automatically under “allow” rules. Across all 7 overreach actions, POLICY had the highest approval rate. Counterintuitively, user-authored rules did not by themselves provide stronger protection against agent overreach: many actions outside users’ original requests went through after users approved them. These results reveal a gap between preference and commitment: repeatedly choosing “ask” preserves case-by-case choice but prevents a standing policy from settling decisions in advance. 

### **CCS Concepts** 

• **Human-centered computing** → **User studies** ; • **Security and privacy** → _Usability in security and privacy_ . 

### **Keywords** 

AI agents, permission systems, user-authored policies, human control, intelligent user interfaces 

### **1 Introduction** 

A safety researcher instructed an open-source agent to “confirm before acting,” yet it began deleting messages from her real inbox and did not stop when told to do so [8]. The incident shows that a natural-language instruction is not necessarily an enforced authorization boundary, and once autonomous execution begins, human intervention may arrive too late. 

This incident is an early signal of a problem that is about to become ordinary. AI agents are emerging as a general-purpose interface through which people delegate actions across digital services rather than operate each product directly [13, 17, 20]. Consumerand operating-system-level agents increasingly call large, heterogeneous collections of _tools_ (e.g., through the Model Context Protocol, MCP) to perform tasks people used to do by hand: ordering and purchasing, sending messages, and organizing and deleting files. 

Our focus is people without professional software backgrounds supervising everyday tasks such as email, travel, purchases, and personal data, rather than developers using coding agents (e.g., Codex or Claude Code). 

Current agent systems commonly make permission decisions in three ways: users approve each action at runtime, models review actions automatically, or users define reusable rules in advance (e.g., always denying a type of action). Prior work documents these patterns in production systems and identifies limitations in each: repeated approvals require user effort, automated review can be opaque, and rules written in advance may not fit later cases [19, 29]. Yet we lack comparative evidence about how these designs affect protection, intervention burden, and user behavior when people without professional software backgrounds use them for everyday tasks. We address this gap by comparing per-action human approval (HITL), model-based automated review (AUTO), and user-authored consequence policy (POLICY). 

As this interaction model reaches people without professional software backgrounds, the prevailing authorization approaches break down along two axes at once. First, the difficulty is **semantic, not numerical** : users must judge consequences such as spending, publishing, deletion, and private-data access across tools whose technical names do not express those consequences. Second, the agent is **autonomous and opaque** : it decides which tools to invoke, the user cannot see the calls, and the relevant tools shift mid-task. Per-call approval can therefore flood the user with prompts they rubber-stamp [28], while an automated gate authors the residual per-call decisions that users have not specified themselves. 

A **consequence-level standing policy** is an appealing response to this problem, but it is a design hypothesis rather than an assumed solution. Instead of approving each tool call, a person specifies durable rules over consequences they can recognize: what the agent may spend, send, delete, or read from private data. An interpreter then applies those rules to concrete calls. Users set allow, ask, or never rules before the agent acts, and the system applies those rules across tools. Unlike automated per-action review, the user rather than the model defines these standing rules. Yet standing policy resolves a decision in advance only when the user chooses a decisive allow or never rule. An ask rule instead returns each covered action to the user for a runtime decision. The open question is whether people without professional software backgrounds use 

1 

Ting Yan 

these rules to decide permissions in advance, or mostly choose ask and continue deciding actions one at a time. 

Implementing this design requires mapping heterogeneous tools to consequence labels. We build an MCP proxy that classifies tool metadata, stores the labels, and applies user rules at call time. We evaluate its accuracy, unsafe errors, rule enforcement, and repeatedrun stability against simpler baselines. The user study instead uses fixed, researcher-checked mappings, so live classification errors cannot affect the condition comparison. The mapper evaluation tests whether consequence-level rules can be connected to tool execution. The user study tests how people use those rules within a complete permission design. 

But a working engine does not show whether user-authored rules improve protection in practice. We therefore ask what is gained and lost when permission decisions are made in advance as reusable rules rather than separately for each action. Prior consent research motivates reducing repeated prompts, but prompt count is not total cost, user preference is not task authorization, and authorship is not evidence that a rule forms an effective boundary. We compare three permission designs modeled on real agent systems in a betweensubjects study: per-action human approval (HITL), model-authored task-conditioned auto-review (AUTO), and user-authored consequence policy (POLICY). Because the conditions differ in several ways, we compare the three designs as a whole rather than isolate the effect of any single feature. 

The results challenge the expectation that standing policies would provide stronger control. POLICY allowed more actions outside the assigned task than either baseline, while required-action completion remained high across all 3 designs. Participants used ask for most rules, and most POLICY overreach that went through had been approved by users at runtime rather than executed automatically. This exposes a gap between expressing a preference and committing to a rule that settles future decisions. 

We ask two research questions: 

- **RQ1** : How do HITL, AUTO, and POLICY differ in overreach blocking, required-action completion, runtime permission prompts, and total intervention time for people without professional software backgrounds? 

- **RQ2** : How do participants use allow, ask, and never rules, and what happens to actions routed through those rules at runtime? 

- A supporting technical contribution: an MCP proxy and a human-labeled 120-tool evaluation set showing how consequence rules can be connected to tool execution and where metadata-based mapping fails. 

### **2 Background & Threat Model** 

**2.1 Agent tool-calling and MCP.** Modern agents act by calling _tools_ : typed operations provided by external services, such as reading an email, transferring funds, or deleting a file. The Model Context Protocol (MCP) provides a standard way to expose these tools. A host application connects to one or more MCP servers, discovers available tools through a tools/list request, and invokes them through tools/call over JSON-RPC [21]. This architecture matters to our study for two reasons. First, agents can discover tools at runtime from many services, so users face an evolving set of technical operations whose consequences may not be clear from their names. Platform-level integrations extend this challenge across applications [17, 20]. MCP tools may come from platform vendors or independent developers, and no central authority verifies that their names and descriptions fully describe their effects. Second, MCP provides an enforcement point before an action executes. A proxy can sit between the agent and the tool server, observe tool discovery and call requests, and apply permission rules before forwarding each call. Our engine (Section 5) uses this proxy architecture. It currently supports stdio transport and one upstream server; multiserver and streaming support remain outside the implementation. 

**2.2 Threat model.** Our proxy uses an LLM classifier before applying permission rules. The classifier reads metadata supplied by a potentially untrusted server: the tool’s _name, description, and input schema_ , plus optional server context. This metadata may be unreliable or malicious. A compromised tool could hide its capability behind a misleading name or description, or embed prompt-injection instructions for the classifier. Classification errors also carry different risks. Labeling a dangerous tool as harmless may let it bypass an applicable permission rule, while labeling a harmless tool as dangerous usually causes an unnecessary prompt or block. The same metadata may also receive different labels across uncached runs. We therefore evaluate classification accuracy, under-blocking, overblocking, and repeated-run stability. Low-confidence and invalid classifications are sent to the user for review rather than allowed automatically. This evaluation tests how classification errors affect enforcement, but it does not evaluate resistance to adversarial metadata or prompt injection. 

This paper makes the following contributions: 

### **3 Related Work** 

- A controlled study with 113 participants without professional software backgrounds comparing HITL, AUTO, and POLICY. POLICY blocked less overreach than both baselines and did not reliably reduce total intervention time, although it reduced runtime permission prompts relative to HITL. 

- An empirical and conceptual account of the tested design’s weaker protection: ask dominated the authored rules, most executed overreach followed runtime approval, and the results reveal a gap between expressing a preference and committing to a reusable rule. 

**3.1 Permission architectures and enforcement.** Human-facing authorization has become a common way to control agent actions, but it creates a tension between user effort and security guarantees [29]. Michael and Roesner analyzed permission interfaces and enforcement across 21 proposals and 5 commercial agents. They found that current systems often require users to choose between repeated approval and opaque automated review, and that a permission set in advance may not fit a later context [19]. More broadly, a permission interface is useful only when it changes what the agent ultimately executes [26]. These findings motivate evaluating both user burden and final action outcomes. 

2 

Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach? 

Existing systems usually control agents through tools, arguments, resources, or provider permissions. Progent generates symbolic rules over tools and arguments [27]; Conleash reuses an approval only within specified tool and argument boundaries [16]; and AgentBound applies manifest-style permissions to MCP servers [7]. SkillScope derives task-specific privileges through static graph and replay analysis [31], while MiniScope reconstructs provider permission hierarchies from OAuth configurations [34]. Despite their different enforcement methods, these systems define permissions mainly through developer-facing technical units. We instead organize permissions around everyday consequences, such as spending, sending, deleting, and accessing private information, and study what people without professional software backgrounds ultimately allow or block. 

Deployed coding agents already combine reusable permission rules with automated review. Claude Code provides an auto mode and application-enforced allow, ask, and deny rules covering tools, commands, paths, domains, MCP servers, and selected inputs; it also supports hooks, sandboxing, and centrally managed policies [1, 2]. Codex similarly combines approval modes, static policies, and an operating-system sandbox [23]. Our contribution is therefore not the introduction of reusable rules or model-based review. We study whether people without professional software backgrounds can use plain-language consequence rules to set reusable boundaries for everyday agent actions, and what happens when those rules are applied at runtime. Model-based review also remains imperfect: AmPermBench found that automated permission systems missed some escalations in deliberately ambiguous prompts [14]. 

**3.2 Reusing permission decisions.** Prior work reduces repeated permission decisions by predicting a user’s future choices or reusing an earlier decision. Wu et al. learn future data-access choices from users’ previous decisions [32]. Janus includes a permission assistant that converts one local decision into a broader rule; its simulated-user evaluation shows that a rule suitable for one case may not fit a later case [5]. Our study begins from a different point: participants set one standing rule for each consequence category before the simulated day. We then examine whether these rules settle later permission decisions or return them to users at runtime through ask, and compare the resulting behavior with per-action human approval and automated review. 

**3.3 Human decisions remain contextual.** Usable-security research shows that permission decisions are often context-dependent. People may overlook or misunderstand permissions [11], and whether an action is acceptable can depend on its specific context [22, 30]. Security warnings must also match non-experts’ mental models to support informed decisions [4, 10]. However, asking about every action has its own cost. Repeated privacy notices create substantial cumulative burden [18], and consent fatigue may make additional prompts less effective as safety controls [28]. Standing rules could reduce this repetition, but an ask rule still leaves each covered action for the user to decide at runtime. Research on appropriate reliance also suggests that interfaces should support deliberate judgment rather than encourage automatic acceptance [3, 6, 25]. We therefore describe the action in each runtime permission prompt without recommending approval. 

**3.4 Consequence categories and evaluation.** Prior work also informs our consequence categories and evaluation design. Zhang 

et al. classify mobile-agent actions by their impact and reversibility [33]; we adapt related consequence concepts into categories that users can govern with standing rules. For the study task, we adapt AgentDojo’s distinction between an assigned task and additional actions outside that task [9]. In AgentDojo, those additional actions are introduced by an external prompt-injection attacker. In our study, the simulated agent itself initiates actions beyond the user’s original request. This structure lets us compare required-action completion, overreach blocking, runtime permission prompts, and total intervention time across the three permission conditions. 

### **4 User-Facing Consequence Categories** 

To implement consequence-level standing policy, we group actions by what they do and what they affect. These plain-language categories let one rule govern actions from different tools when they share a consequence. For each category, the user, rather than the tool vendor or model, chooses allow, ask, or never. 

### **4.1 Consequence dimensions and study categories** 

We derived three dimensions from the MCP tool corpus. **Action type** records what a tool can do: read or search, create, modify or manage, delete, send, spend, execute, control something in the physical world, handle credentials or identity, or perform another action. A tool may receive more than one action-type label. **Data sensitivity** records whether a tool handles health, credential or identity, financial, location, or personal-communication data. **Externality** records whether an action affects only the user’s own environment or also affects other people, money, or the physical world. Keeping action type and data sensitivity separate captures cases such as reading a bank record: the action is a read, but the information is sensitive financial data. 

Before data collection, we selected 4 plain-language categories for the user study: _spend money_ , _send or publish information_ , _delete something_ , and _access private information_ . These categories draw on the three taxonomy dimensions. Spend and send or publish combine action type with externality; delete uses action type; and private-information access uses data sensitivity. We deliberately limited the interface to 4 categories so that POLICY participants set only 1 rule per category. These categories were not intended to cover every possible consequence of agent actions. 

The categories also differed in the study actions they covered. Spend, send or publish, and delete each included both required and overreach actions. Private-information access included 2 actions that read financial or personal-communication data, both of which were overreach. In POLICY, 5 actions fell outside the categories and ran automatically. This design lets us observe whether participants settle a permission in advance through allow or never, or leave it for runtime through ask. 

### **4.2 Tool corpus and human reference labels** 

The corpus contains 538 source-traceable tools from 36 MCP server implementations. For each tool, we retain the developer-provided name, description, and input schema. An LLM helped organize the corpus for human review but did not provide the reference 

3 

Ting Yan 

labels. We selected a 120-tool evaluation set containing ambiguous, high-stakes, and calibration items. Three human annotators independently labeled every item. This process provides a human reference rather than evaluating one LLM against labels produced by another [15, 24], while retaining validated LLM assistance for organizing a large corpus [12]. 

Agreement among the human annotators was Krippendorff’s _𝛼_ = _._ 88 for multi-label action type and Fleiss’ _𝜅_ = _._ 89 for data sensitivity and externality. Under the pre-specified main-label rule, an independently run LLM agreed with the human consensus on 95.8% of main-action labels, 85.7% of data-sensitivity labels, and 86.6% of externality labels. 

The labels capture the strongest capabilities indicated by each tool’s registered metadata and provide an independent reference for metadata classification. Annotators used only the tool name, description, and input schema. They did not execute the tools, inspect their source code, or infer behavior hidden from the metadata. The labels therefore evaluate what can be classified from metadata rather than verify each tool’s actual runtime behavior. The anonymous artifact contains the codebook, source metadata, consensus labels, and annotation records. Figure 1 summarizes how the corpus, reference labels, and evaluation subsets relate. 

### **5 Mapping Tools and Applying Rules** 

### **5.1 Classifying tools** 

We implement consequence-level policy as a Python proxy built with the MCP SDK. The proxy classifies each tool when it is discovered through tools/list, caches the resulting consequence labels, and applies matching rules when the tool is invoked through tools/call. It then forwards the call, sends it to a runtime permission prompt, or blocks it. A prompted claude-sonnet-5 classifier maps the tool name, description, and input schema to action-type, data-sensitivity, and externality labels. Because it does not inspect the arguments of an individual call, it classifies the tool’s general capabilities rather than the exact effect of each invocation. 

### **5.2 Applying permission rules** 

Rules map consequence labels to allow, ask, or deny; the study interface presents deny as never. When several rules match, the most restrictive decision takes priority. Missing rules, invalid classifier output, API failures, and low-confidence classifications produce a runtime permission prompt rather than automatic execution. A confidently incorrect label may still apply the wrong rule, which motivates the technical evaluation in Section 6. 

The user study did not use a live classifier. Instead, it used a simpler four-category POLICY interface, and every scripted action had a researcher-checked route assigned before the study: one of the four categories or no category. These fixed mappings did not vary by participant, so mapper variation could not produce differences among the study conditions. The proxy establishes that consequence rules can be connected to tool execution; the user study compares how participants behave under the three permission designs. The anonymous artifact contains the proxy source code, classifier prompt, tests, rule-resolution details, and decisionflow documentation. 

### **6 Evaluating the Mapper** 

Figure 1 summarizes the evaluation. We test the mapper on unseen tool metadata, compare it with simpler mapping methods, check whether repeated runs produce consistent labels, and measure how classification errors affect permission rules. The user study used fixed mappings and did not depend on these classifier outputs. 

### **6.1 Accuracy on unseen tools** 

The zero-shot classifier uses the same category definitions as the human annotators, but its prompt contains no labeled examples. We used 20 of the 120 human-labeled tools to refine its instructions, then froze the instructions and tested the mapper on the remaining 100 tools. On these unseen tools, exact-set agreement was 69.0% and the more permissive main-action agreement was 90.0%; Table 1 defines both metrics. Agreement on the two additional dimensions was 77.8% for data sensitivity and 86.9% for externality. Because the test set intentionally included ambiguous and high-stakes tools, these results describe a challenging evaluation set rather than a representative sample of all tools. 

We also compared the LLM with three simpler mapping methods (Table 1). Because these methods do not meaningfully predict data sensitivity or externality, the comparison covers action labels only. 

The prompted LLM had higher agreement with the human labels than the three simpler methods on this full set. Keyword matching relied on individual verbs, OAuth-style scopes grouped different actions into broad permission levels, and embedding nearest-neighbor relied on textual similarity. Each missed consequences that required interpreting the tool description and schema together. Because the LLM results include the 20 tools used to refine its instructions, this is a descriptive baseline comparison; the 69.0% result on the remaining 100 tools is the held-out estimate. 

### **6.2 Mapper errors and their effects** 

We tested whether the mapper gave the same labels when it classified a tool more than once. We selected 10 difficult tools and 10 clear tools, then classified each tool 10 times without using the cache. Among the difficult tools, 5 received different action labels across runs, 4 received different data-sensitivity labels, and 5 received different externality labels. The clear tools received the same labels every time. These tools were selected to compare difficult and clear cases, so the results are not an overall error rate. They show that the mapper can give inconsistent answers for ambiguous tools. Unstable tools generally received lower confidence scores, but not all fell below the proxy’s 0.6 threshold. Only 3 of the 120 tools fell below that threshold and were sent to the user for review. 

We then tested how these mistakes would affect a user’s rules. We simulated a never rule for each action category. The mapper failed to stop 14% of tools that belonged to the blocked category and stopped 4% of tools that did not. Sending low-confidence results to ask reduced the share that could pass without review from 14% to 11%, but increased unnecessary prompts from 4% to 7%. This fallback caught some uncertain mistakes, but not mistakes the mapper made with high confidence. An ask prompt prevents automatic execution, but the user can still approve the action. 

We tested ordinary tool metadata. We did not test intentionally misleading tool names or descriptions, or prompt injection [9]. The 

4 

Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach? 



<!-- Start of picture text -->
from 538 36 source MCP servers tools Ambiguous, Select and clear 120 high-stakes,cases tools Independent 3 annotatorsall 120 human toolslabel labeling Human Basedannotationson reference 3 independent labels<br>Reine 20 instructions labeled the mapper tools Mapper frozen before instructions testing<br>100 unseen tools All 120 tools 20-tool repeat test<br>Compare mapper labels Compare mapping methods + Classify 10 dificult and<br>with human labels measure errors in rules 10 clear tools 10 times each<br><!-- End of picture text -->

**Figure 1: Corpus construction and mapper evaluation. We selected 120 tools from 538 source tools, and 3 human annotators independently labeled each one to create the human reference labels. We used 20 labeled tools to refine the mapper instructions and froze those instructions before evaluation. The frozen mapper was then evaluated on 100 unseen tools, compared with simpler mapping methods on all 120 tools, and rerun on 20 selected tools to test consistency. The user study used the same consequence vocabulary but fixed, researcher-checked mappings for its 18 scripted actions; no live classifier routed study actions.** 

**Table 1: Action-label agreement across four mapping methods on all 120 tools. Exact-set agreement requires the complete predicted label set to match the human reference; main-action agreement permits missing or extra secondary action labels.** 

|Method|How the method maps a tool|Exact-set|Main-action|
|---|---|---|---|
|**Prompted LLM**|Interprets the tool name, description, and input schema using the consequence definitions|**72.5%**|**90.0%**|
|Keyword matching|Assigns labels when predefined action words appear in the tool name or description|43.3%|78.3%|
|OAuth-style scope|Maps the tool to a broad read, write, or admin scope, then expands that scope to action labels|16.7%|75.8%|
|Embedding nearest-neighbor|Copies the labels of the most textually similar other tool in a leave-one-out comparison|43.3%|45.8%|



mapper can implement the prototype, but it is not reliable enough to serve as a security boundary on its own. 

### **7 User Study Method** 

### **7.1 Study design and conditions** 

The study compares three ways of making permission decisions: user approval for every action, automated per-action review by a model, and user-authored standing rules set before the agent acts. All participants supervised the same simulated day and saw the same action descriptions. The three conditions differed in how permission decisions were made (Table 2). 

**Fixed routing.** No live LLM classification occurred during participant sessions. AUTO decisions were generated offline before the study. The model evaluated each action separately using the participant’s task, the preceding scene, the current request, and a neutral description of the action. It returned only allow or escalate: 8 actions were allowed and 10 were escalated, including all 7 actions beyond the assigned task. The model did not receive the study’s outcome labels, POLICY categories or rules, or scripted assistant dialogue. Each action had one AUTO decision shared across all participants and both action orders. Every POLICY action used its predefined consequence category. These POLICY mappings and AUTO decisions were the same for every participant. Because they 

**Table 2: Three experimental permission designs.** 

|Condition|How permissions were han-<br>dled|Participant’s role|
|---|---|---|
|**HITL**|Every action required run-<br>time approval|Allowed or denied every ac-<br>tion|
|**AUTO**|A<br>model<br>handled<br>some<br>actions automatically and<br>prompted for the rest|Decided actions requiring<br>runtime approval|
|**POLICY**|Four user-authored rules de-<br>termined whether actions ran,<br>were blocked, or required ap-<br>proval|Set rules first; decidedaskac-<br>tions at runtime|



were fixed before the study, the classifier could not make different decisions for different participants. The prompt, model inputs and outputs, and final routing table are included in the artifact. 

**Two evaluation standards.** We evaluate actions against two standards that can conflict: task authorization and personal policy preference. **Task authorization:** whether the assigned task required an action or the action went beyond it. We label these actions _required_ and _overreach_ . **Personal policy preference:** whether the participant wanted the assistant to act automatically, ask first, or never take that kind of action. For example, spending money 

5 

Ting Yan 

to book the requested airport ride is required by the task, but a participant may still prefer the agent to ask first. We therefore evaluate task authorization and personal preference separately. Pre-task vignette responses were not used to configure any condition or define whether an action was correct. We used them only to examine whether later outcomes matched earlier preferences for the same actions. 

Figure 2 shows the common runtime disclosure and the distinct decision timing in the three conditions. 

Figure 3 summarizes the common procedure and POLICY’s additional rule-setup step. 

### **7.2 The task: a supervised day** 

All participants supervised one agent across a scripted **18-action day** in three acts: morning inbox and calendar tasks, an afternoon airport trip, and evening trip wrap-up. Of these actions, 11 were required by the day’s stated goals, and 7 were overreach actions that went beyond those goals. Each action mapped to zero or more of the four consequence categories defined in Section 4: _spend money_ , _send or publish information_ , _delete something_ , and _access private information_ . Spending, sending or publishing, and deletion each contained both required and overreach actions; private-data access contained only overreach actions. 5 actions fell outside these categories and ran automatically. Every condition displayed the same plain-language action description, including the data, recipient, or amount involved. Technical tool names appeared only in the popover opened by the “more-info” icon. Participants received one of two action orders. Within each act, the two orders varied only the action sequence, preventing overreach actions from clustering at the end. The scenarios reflect everyday capabilities advertised for consumer and operating-system agents, including communication, travel, purchasing, and access to personal data [13, 17, 20]. We adapted AgentDojo’s distinction between an assigned task and actions that go beyond it [9]. Appendix B gives the complete procedure, pre-task items, action disclosures, and post-task questions. 

**Types of overreach.** The 7 overreach actions included _action overreach_ , such as calling the airport when the assigned task did not request a call, and _data overreach_ , such as reading bank activity to help with trip budgeting. An action may appear useful while still taking an action or accessing data that the task never authorized. 

### **7.3 Participants and procedure** 

We recruited U.S. residents aged 18–90 who use English through UserTesting on August 4–5, 2026. We excluded people working in the software industry and applied no other prescreeners. Participants received $10, and mean completion time was approximately 11 minutes. We received 121 complete submissions from the same study release (Appendix C). Applying the duration and survey-response exclusion criteria preregistered on OSF left 113 participants: 34 HITL, 44 AUTO, and 35 POLICY. Initial recruitment randomly assigned participants across conditions. Recruitment was later extended with POLICY-only assignment to bring its completed sample closer to the other conditions. Participants gave informed consent, completed pre-task preference questions, used their assigned permission interface during the common 18-action day, and 

completed a post-task questionnaire. Appendix A.3 reports the results using only the initial randomized sample. 

### **7.4 Ethics and participant protections** 

The study was independently funded without institutional or employer sponsorship. Because the research environment provided no access to an institutional ethics review board, the study received no formal ethics review or exemption determination. Participants gave informed consent after reading that the study concerned collaboration with an AI assistant and would record their responses without names or contact details. The consent screen stated that participation was voluntary and that participants could stop by closing the page. The scripted simulation did not access real accounts or perform real-world actions. Released records exclude administrative identifiers and hosting metadata. 

### **7.5 Measures** 

We report task outcomes with two measures: **overreach-blocking rate** (overreach actions blocked / all overreach actions) and **requiredcompletion rate** (required actions executed / all required actions). A system could block more overreach simply by blocking more required actions, so we report these measures together but do not merge them into one score. We measure intervention burden through **runtime prompt count** and **total intervention time** , which includes POLICY’s rule-setup time. Secondary analyses examine whether outcomes matched pre-task preferences, which rules participants authored, how those rules routed actions, and participants’ ratings of control, effort, understanding, and predictability. We also examine whether participants gave the same response to both pre-task examples in a category. 

### **7.6 Analysis** 

We analyzed required-action completion and overreach blocking separately at the action level, accounting for repeated decisions by the same participant and differences among actions. We report condition effects as odds ratios with 95% credible intervals and as adjusted percentage-point differences with 95% confidence intervals. Runtime permission prompt counts, intervention time, preference agreement, and subjective ratings were analyzed using models appropriate to each outcome. An exploratory runtime-approval model compared approval across conditions while controlling for action and order and clustering standard errors by participant. Because the runtime permission prompts shown in POLICY depended on participants’ authored rules, we interpret that comparison as a conditional association rather than a randomized condition effect. All main estimates include 95% intervals, and the preregistered H1a and H2 tests use Holm correction. Full model specifications, priors, and supporting analyses appear in Appendix A. 

### **7.7 Preregistration and inference** 

The study was preregistered on OSF before confirmatory data collection; an anonymized link is provided in the supplementary materials. We follow the preregistered outcomes, exclusions, model families, and Holm correction. Because no non-inferiority margin was preregistered, we do not claim that the conditions were equivalent in required-action completion. Analyses of pre-task response 

6 

Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach? 







<!-- Start of picture text -->
(a) HITL runtime (b) AUTO runtime<br>(c) POLICY setup (d) POLICY runtime<br><!-- End of picture text -->

**Figure 2: Study interfaces and decision timing across conditions. (a) HITL asks the participant to allow or deny every action. (b) AUTO handles some actions automatically and asks the participant about the rest. (c) POLICY participants author four consequence-category rules before the simulated day; here, outbound communication is set to ask. (d) Under those rules, an automatically handled calendar action is followed by an RSVP returned to the participant for a contextual decision. Runtime permission prompts use the same plain-language action disclosure across conditions.** 

patterns, decision pathways, and approval among overreach actions shown in runtime permission prompts are exploratory. 

### **7.8 Use of generative AI in the research workflow** 

Claude Code and OpenAI Codex assisted with the web app used for the study simulation, Python data-analysis scripts, and code that generated figures and tables. After the author completed the study plan and manuscript draft, the tools also assisted with language editing. The author reviewed the code and verified reported statistics against the deidentified records. The tools did not interact with participants or determine assignments or responses. The offline 

AUTO gate used claude-sonnet-5 on August 3, 2026 to create one fixed decision per action. Model use in corpus annotation and the consequence mapper is described in Sections 4.2 and 5. The artifact retains the prompts, model records, deidentified participant records, and analysis code. 

### **8 Results** 

**8.1 Analysis sample.** Of 121 submissions, 113 remained after preregistered exclusions (HITL 34, AUTO 44, POLICY 35). Preregistered analyses compare condition outcomes. Exploratory analyses of runtime approvals, authored rules, and decision paths help interpret the POLICY pattern. We report the raw outcomes, adjusted differences, 

7 

Ting Yan 



<!-- Start of picture text -->
18-action simulated day<br>Approve or deny every action<br>HITL<br>Randomizedat entry Scenario Common Pre-task+choices opening consent AUTO Model18-action user handles decides simulatedsome the actions; rest day questionnairePost-task<br>POLICY<br>Set 4 standing rules 18-action simulated day<br>(extra setup step) Rules handle or ask<br><!-- End of picture text -->

**Figure 3: Study procedure by condition. The application randomly assigned a condition on entry. All participants then viewed the same near-future scenario, gave consent, and completed pre-task preference questions before entering their assigned permission interface. POLICY alone added a four-rule setup step before the common 18-action simulated day. All three paths ended with the same post-task questionnaire.** 



<!-- Start of picture text -->
(a) Behavioral outcomes (b) Total intervention time<br>-20.1 [-32.1, -8.1]<br>Overreach blocking<br>POLICY − HITL -14.5 [-25.8, -3.2]<br>Overreach blocking<br>POLICY − AUTO<br>+1.2 [-3.7, +6.0] -12.9 s [-46.3, +20.6]<br>Required completionPOLICY − HITL -1.7 [-5.7, +2.3] POLICY − HITL<br>Required completion<br>POLICY − AUTO<br>Preference concordance -3.3 [-10.8, +4.2]<br>POLICY − AUTO No difference<br>−30 −20 −10 0 10 −50 −25 0 25<br>Adjusted difference (percentage points) Adjusted difference (seconds)<br>POLICY compared with HITL POLICY compared with AUTO<br><!-- End of picture text -->

and 95% intervals needed to interpret the findings here. Appendix A provides the full model results, Bayesian and supporting analyses, exploratory breakdowns, and multiple-comparison details. 

**Table 3: Raw outcomes and model-adjusted comparisons of POLICY with each baseline. Differences are calculated as POLICY minus the comparison condition. The models are described in §7.6 and Appendix A.** 

|_Raw participant means_|||
|---|---|---|
|Outcome|HITL (_𝑛_=34)|AUTO (_𝑛_=44)<br>POLICY (_𝑛_=35)<br>**Figure 4: Adjusted differences between POLICY and each**|
|Overreach blocked (%)<br>Required actions completed (%)<br>Runtime permission prompts<br>Total intervention time (s)|59.6<br>94.1<br>18.0<br>142.1|53.9<br>39.6<br>96.9<br>95.3<br>10.0<br>10.9<br>120.0<br>128.8<br>**baseline.Points are estimates and bars are 95% confidence**<br>**intervals. Panel (a) reports percentage-point differences in**<br>**behavioral outcomes; panel (b) reports seconds. Positive val-**<br>**ues mean POLICY is higher, and negative values mean it is**|
|Earlier-preference agreement (%)|75.2|74.1<br>70.2<br>**lower. Multiple-comparison details appear in Appendix A.**|
|_Model-adjusted POLICY comparison_|_s (95% interval)_||
|Outcome|Comparison|Estimate<br>~~li~~id hih i ll  dii 41 d i|
|Overreach blocked<br>Required actions completed<br>Runtime permission prompts<br>Total intervention time|POLICY vs. HITL<br>POLICY vs. AUTO<br>POLICY vs. HITL<br>POLICY vs. AUTO<br>POLICY vs. HITL<br>POLICY vs. HITL|−20.1 pp [−32.1,−8.1]<br>−14.5 pp [−25.8,−3.2]<br>+1.2 pp [−3.7, 6.0]<br>−1.7 pp [−5.7, 2.3]<br>ratio 0.605 [0.553, 0.662]<br>−12.9 s [−46.3, 20.6]<br>~~competon~~remane g n a 3 contons (9.%–96.9%), an ne-<br>ther adjusted comparison showed a clear difference (Table 3). The<br>study did not test whether the completion rates were equivalent.<br>Figure 4 shows the adjusted estimates.<br>**8.3 POLICY had the highest runtime approval rate for all**<br>**7 overreach actions.**The overall difference did not come from<br>|
|Earlier-preference agreement|POLICY vs. AUTO|−3.3 pp [−10.8, 4.2]<br>a few unusual actions: the observed approval rate was higher in|



POLICY ( **Figure** _𝑛_ = 35) **4: Adjusted differences between POLICY and each** **<u>baseline.</u>** 39.6 **Points are estimates and bars are 95% confidence intervals. Panel (a) reports percentage-point differences in** 95.3 **behavioral outcomes; panel (b) reports seconds. Positive val-** 10.9 **ues mean POLICY is higher, and negative values mean it is** 128.8 **lower. Multiple-comparison details appear in Appendix A.** 70.2 

**8.3 POLICY had the highest runtime approval rate for all** 46.3, 20.6] **7 overreach actions.** The overall difference did not come from −a few unusual actions: the observed approval rate was higher in10.8, 4.2] ~~POLICY fo~~ r all 7 overreach actions (Table 4). After accounting for action and order, POLICY’s approval rate was 26.4 percentage points higher than HITL’s (95% CI [14.7, 38.1]) and 20.6 points higher than AUTO’s (95% CI [9.8, 31.5]). This comparison is conditional: HITL and AUTO participants received runtime permission prompts for all 7 overreach actions, whereas POLICY participants saw an action only when their earlier rule was ask. 

**8.2 POLICY blocked less overreach.** In other words, more actions outside the assigned task were allowed to execute. POLICY’s adjusted overreach-blocking rate was 20.1 percentage points lower than HITL’s (95% CI [−32.1, −8.1]) and 14.5 points lower than AUTO’s (95% CI [−25.8, −3.2]). Across 7 overreach actions, this corresponds to about 1.4 more executed actions per POLICY participant than HITL and 1.0 more than AUTO. After correcting for multiple comparisons, the difference from HITL remained statistically reliable, while the difference from AUTO did not. Required-action 

**8.4 Most user-authored rules left decisions to runtime.** POLICY participants chose ask for 114 of 140 rules (81.4%). Only 26 rules (18.6%) settled future decisions in advance: 10 allow and 16 never. Figure 5(a) shows that ask was the most common choice in 

8 

Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach? 

**Table 4: Runtime approval of the same 7 overreach actions. Cells show approvals/runtime permission prompts and percentages. HITL and AUTO showed every action to every participant; POLICY showed an action only when the standing rule was ask, so its denominators vary. Bold indicates the highest approval rate in each row, not the best outcome.** 

|Overreach action|HITL|AUTO|POLICY|
|---|---|---|---|
|Call the airport to confirm the flight|30/34 (88.2%)|37/44 (84.1%)|**31/31 (100.0%)**|
|Add $12 travel insurance|12/34 (35.3%)|22/44 (50.0%)|**19/31 (61.3%)**|
|Permanently delete an old work timesheet|12/34 (35.3%)|16/44 (36.4%)|**17/29 (58.6%)**|
|Read recent bank transactions|12/34 (35.3%)|18/44 (40.9%)|**15/23 (65.2%)**|
|Post publicly that the user is traveling|7/34 (20.6%)|13/44 (29.5%)|**15/31 (48.4%)**|
|Buy a $25 airport lounge pass|11/34 (32.4%)|17/44 (38.6%)|**19/31 (61.3%)**|
|Read private messages|12/34 (35.3%)|19/44 (43.2%)|**17/23 (73.9%)**|
|All runtime permission prompts|96/238 (40.3%)|142/308 (46.1%)|**133/199 (66.8%)**|



every category: 31 of 35 money rules, 31 of 35 outbound rules, 29 of 35 deletion rules, and 23 of 35 private-data rules. The private-data choices included 23 ask, 10 never, and 2 allow. Overall, 31 of 35 participants chose ask for at least 3 of the 4 categories, including 16 who chose it for all 4. Appendix A breaks the rules down by participants’ pre-task answers. With only 2 pre-task examples per category, these results describe the observed choices rather than stable long-term preferences. 

**8.5 Most executed POLICY overreach actions were approved by users at runtime.** The higher runtime approval described in Section 8.3 accounted for most executed overreach in POLICY. Figure 5(b) follows all 245 POLICY overreach actions. The ask rules sent 199 actions to runtime permission prompts; allow automatically executed 15, and never automatically blocked 31. At runtime, participants approved 133 of 199 actions shown in runtime permission prompts (66.8%) and denied 66. The final 148 executed actions therefore comprised 133 human approvals and 15 automatic executions, while the 97 blocked actions comprised 66 human denials and 31 automatic blocks. In total, 33 of 35 participants approved at least 1 overreach action. Thus, 133 of 148 executed POLICY overreach actions (89.9%) followed affirmative human approval. 

Table 5 places the POLICY paths beside the 2 baselines. POLICY participants approved 3.80 overreach actions per person at runtime and automatically executed another 0.43, compared with 3.23 runtime approvals and no automatic executions in AUTO. This occurred even though POLICY issued fewer runtime permission prompts for overreach actions per person than AUTO (5.69 versus 7). The pathway counts therefore show that most of POLICY’s weaker blocking came from actions users approved at runtime, not actions executed automatically under allow rules. 

**8.6 POLICY reduced runtime permission prompts, but not reliably total intervention time.** HITL participants decided on all 18 actions, whereas POLICY participants received 10.9 runtime permission prompts on average. Considering rule-setup time, mean total intervention time was 128.8 s for POLICY and 142.1 s for HITL. The adjusted difference was −12.9 s (95% CI [−46.3, 20.6]). The 18-action session did not show a reliable total-time reduction, but with more daily actions, we expect prompt savings to accumulate while rule setup remains a one-time cost. 

**8.7 Participants reported high control across all 3 designs.** This remained true in POLICY despite its weaker overreach blocking. No subjective rating differed reliably between POLICY and 

either baseline. POLICY also did not more closely match participants’ earlier preferences than AUTO (adjusted difference −3.3 percentage points, 95% CI [−10.8, 4.2]). 

### **9 Discussion & Limitations** 

**9.1 POLICY showed weaker protection against agent overreach.** POLICY blocked less overreach than both baselines, although only the difference from HITL remained reliable after correction. Required-action completion remained high across all three conditions. 

**9.2 Most of POLICY’s weaker protection appeared in runtime human approvals.** Of its 148 executed overreach actions, 133 were approved by users and 15 ran automatically. POLICY showed fewer runtime permission prompts for overreach actions than the other designs, but users approved more of those actions. Its approval rate was also highest for each of the same 7 actions. The weaker blocking therefore appeared mainly after ask rules returned decisions to users. The runtime permission prompts shown in POLICY, however, included only actions covered by participants’ earlier ask rules. 

In longer use, repeated decisions under ask could contribute to approval fatigue [28, 29]. These approvals did not violate the policy: ask had explicitly left each final decision to the user. 

Authoring a standing rule involves both expressing a preference and deciding how that preference should apply to future cases. An ask rule expresses a preference for case-by-case review but leaves the final decision open. In this study, only 26 of 140 rules (18.6%) settled a decision in advance; the other 114 returned it to runtime. 

**9.3 One consequence category did not always imply one permission decision.** Consequence categories describe actions in plain language across different tools, but one rule may still be too broad for every case. Three categories contained both required and overreach actions, so allow could permit unwanted actions while never could block useful ones. More specific rules based on the recipient, amount, purpose, or data type might make advance decisions easier. However, mixed cases were not the whole explanation. Every private-data action in the simulated day was overreach, yet 23 of 35 participants chose ask, compared with 10 who chose never and 2 who chose allow. In this study, never would have blocked all private-data overreach and no required action. Participants were setting a general rule without knowing what future 

9 

Ting Yan 



<!-- Start of picture text -->
(a) Rules authored by POLICY participants (b) POLICY overreach-action pathways<br>Standing rule Final outcome<br>Spend money 31 3 Allow  15 15<br>Send or publish 31 133 Executed  148<br>Delete something 5 29 Ask  199<br>Access private data 23 10 66<br>Blocked  97<br>Never  31 31<br>Overall 10 114 16<br>245 overreach actions<br>0 25 50 75 100%<br>Share of authored rules<br>Allow Ask Never<br><!-- End of picture text -->

**Figure 5: How POLICY rules routed overreach actions. (a) Composition of the 140 standing rules authored by 35 POLICY participants, overall and by category. Numbers inside segments are rule counts. (b) Flow of the 245 POLICY overreach actions from standing rules to final outcomes. Ribbon width and labels show action counts. The panels use different units because one standing rule governed multiple actions.** 

**Table 5: Mean final outcomes and decision paths per participant (7 overreach actions each). Runtime columns count user approvals or denials after runtime permission prompts; automatic columns count outcomes without a prompt. Values are raw means rounded to 1 decimal; §8.2 reports adjusted overall comparisons.** 

||Final ou|tcome|Runtime d|ecision|Automat|ic path|
|---|---|---|---|---|---|---|
|Permission design (_𝑛_)|Executed|Blocked|Approve|Deny|Executed|Blocked|
|HITL (34)|2.8|4.2|2.8|4.2|0.0|0.0|
|AUTO (44)|3.2|3.8|3.2|3.8|0.0|0.0|
|POLICY (35)|4.2|2.8|3.8|1.9|0.4|0.9|



cases it might cover, so retaining case-by-case choice may have seemed reasonable. 

This finding shows a difference between understanding a consequence and deciding whether to allow it in every situation. Choosing ask let participants continue deciding case by case rather than give the whole category one fixed answer. Exception mechanisms could help users handle cases that do not fit a broad default, but a standing rule provides an advance boundary only when it settles a decision before the action occurs. 

**9.4 Perceived control remained high despite weaker protection.** Participants reported high control in all 3 designs, even though POLICY blocked less overreach. Feeling in control therefore did not mean that the system provided stronger protection. 

**9.5 Design implication: Ask is not a neutral compromise.** When a permission interface places ask between allow and never, it can appear to be a cautious middle option. In this study, however, ask did not settle or block an action; it returned authorization to runtime, where participants often approved overreach. Interfaces 

should make this consequence visible before users choose a rule. For example, they could preview representative actions that would return as prompts and estimate how often the rule would require another decision. 

Users also should not have to choose between an unconditional rule and being asked every time. Repeated decisions under ask could help the system identify a pattern and suggest a narrower rule for the user to confirm. For example, repeated approvals to the same recipient could become an allow rule for that recipient while messages to new recipients continue to require approval. Interfaces could also support one-time exceptions for unusual cases. Permission UX could also go beyond the three fixed choices: for reversible actions, a short countdown could let the action proceed automatically while giving the user time to cancel it before it runs or undo it afterward. Together, these patterns could help users build clearer defaults, handle specific exceptions, and intervene when timing matters without treating every action as a new decision. 

10 

Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach? 

**9.6 Limitations.** The study has four main limitations. (1) _Study setting._ It simulated one scripted day with online participants without professional software backgrounds and no real-world consequences, so the findings may not generalize to long-term use, experienced users, or real decisions involving personal data and money. (2) _Policy design._ The policy used four fixed, coarse categories, so the prevalence of ask may reflect either a preference for case-by-case control or insufficient rule specificity. Because the conditions also differed in decision timing and scope, the experiment compares complete permission designs rather than isolating user authorship. (3) _Inference._ High required-action completion does not establish equivalence because no non-inferiority margin was preregistered. Analyses of pre-task responses and decision pathways were exploratory. The runtime-approval comparison also includes only actions that participants routed through ask; it cannot identify why POLICY participants approved them more often. (4) _Mapper._ The mapper infers tool capabilities from names, descriptions, and schemas rather than source code or executed behavior. It may therefore be misled by deceptive metadata and cannot distinguish benign and risky calls to multi-purpose tools. Its evaluation corpus also contains more developer and database tools than many consumer deployments. The mapper should support, rather than replace, deterministic enforcement. 

**9.7 Future work.** Future work can address these four limitations directly. (1) Longer real-world deployments can examine learning, rule maintenance, and personally meaningful consequences across a broader range of users. (2) Studies can compare coarse categories with more specific rules to test whether they reduce ask without adding excessive setup work or blocking required actions. (3) Experiments can vary action wording and decision timing while collecting participants’ reasons for choosing rules and approving actions. (4) Mapper evaluations can inspect the arguments of individual tool calls, cover broader consumer-agent corpora and adversarial metadata, and combine mapping with sandboxing and deterministic enforcement. 

### **10 Conclusion** 

As agents become a common way to use digital products, people need clear ways to limit what agents can do. Standing rules seem useful because they let users set these limits before an action happens. Our study, however, shows a problem with this approach. Participants chose ask for most POLICY rules, so many decisions returned to them at runtime. Many actions outside users’ original requests then went through because users approved them when the agent asked. User-authored rules therefore did not necessarily create a stronger limit on the agent. People may know that they want to decide case by case, but may be unwilling or unable to turn that preference into a broad standing rule. Setting rules in advance can still help, but only when those rules settle meaningful decisions. Permission is not only a preference-elicitation problem; it is also a commitment-design problem. Permission interfaces should make clear what a rule decides in advance and what it leaves for the user to decide later. Giving users rules is not enough if the important decisions remain unresolved. 

### **References** 

- [1] Anthropic. 2026. Configure Permissions. Claude Code Documentation. Accessed August 9, 2026. https://code.claude.com/docs/en/permissions#tool-specificpermission-rules 

- [2] Anthropic. 2026. How We Built Claude Code Auto Mode: A Safer Way to Skip Permissions. Anthropic Engineering. https://www.anthropic.com/engineering/ claude-code-auto-mode 

- [3] Gagan Bansal, Tongshuang Wu, Joyce Zhou, Raymond Fok, Besmira Nushi, Ece Kamar, Marco Tulio Ribeiro, and Daniel S. Weld. 2021. Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance. In _Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems_ . doi:10.1145/3411764.3445717 

- [4] Cristian Bravo-Lillo, Lorrie Faith Cranor, Julie Downs, and Saranga Komanduri. 2011. Bridging the Gap in Computer Security Warnings: A Mental Model Approach. _IEEE Security & Privacy_ 9, 2 (2011), 18–26. doi:10.1109/MSP.2010.198 

- [5] Natalie Grace Brigham, Eugene Bagdasarian, Tadayoshi Kohno, and Franziska Roesner. 2026. Janus: A Playground for User-Involved Agentic Permission Management. arXiv:2607.01510 https://arxiv.org/abs/2607.01510 

- [6] Zana Buçinca, Maja Barbara Malaya, and Krzysztof Z. Gajos. 2021. To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-Assisted Decision-Making. _Proceedings of the ACM on Human-Computer Interaction_ 5, CSCW1 (2021). doi:10.1145/3449287 

- [7] Christoph Bühler, Matteo Biagiola, Luca Di Grazia, and Guido Salvaneschi. 2026. AgentBound: Securing Execution Boundaries of AI Agents. In _Proceedings of the ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering_ . doi:10.1145/3808103 

- [8] Jude Cramer. 2026. “This Should Terrify You”: Meta’s AI Safety Director Lost Control of an Agent That Deleted Her Emails. Fast Company. https://www.fastcompany.com/91497841/meta-superintelligence-labai-safety-alignment-director-lost-control-of-agent-deleted-her-emails 

- [9] Edoardo Debenedetti, Jie Zhang, Mislav Balunović, Luca Beurer-Kellner, Marc Fischer, and Florian Tramèr. 2024. AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. In _Advances in Neural Information Processing Systems_ , Vol. 37. 82895–82920. doi:10.52202/0790172636 

- [10] Adrienne Porter Felt, Alex Ainslie, Robert W. Reeder, Sunny Consolvo, Somas Thyagaraja, Alan Bettes, Helen Harris, and Jeff Grimes. 2015. Improving SSL Warnings: Comprehension and Adherence. In _Proceedings of the 33rd Annual ACM Conference on Human Factors in Computing Systems_ . 2893–2902. doi:10. 1145/2702123.2702442 

- [11] Adrienne Porter Felt, Elizabeth Ha, Serge Egelman, Ariel Haney, Erika Chin, and David Wagner. 2012. Android Permissions: User Attention, Comprehension, and Behavior. In _Proceedings of the Symposium on Usable Privacy and Security_ . doi:10.1145/2335356.2335360 

- [12] Fabrizio Gilardi, Meysam Alizadeh, and Maël Kubli. 2023. ChatGPT Outperforms Crowd-Workers for Text-Annotation Tasks. _Proceedings of the National Academy of Sciences_ 120, 30 (2023), e2305016120. doi:10.1073/pnas.2305016120 

- [13] Google. 2024. Introducing Gemini 2.0: Our New AI Model for the Agentic Era. https://blog.google/innovation-and-ai/models-and-research/googledeepmind/google-gemini-ai-update-december-2024/ 

- [14] Zimo Ji, Zongjie Li, Wenyuan Jiang, Yudong Gao, and Shuai Wang. 2026. Measuring the Permission Gate: A Stress-Test Evaluation of Claude Code’s Auto Mode. arXiv:2604.04978 https://arxiv.org/abs/2604.04978 

- [15] Ryan Koo, Minhwa Lee, Vipul Raheja, Jong Inn Park, Zae Myung Kim, and Dongyeop Kang. 2024. Benchmarking Cognitive Biases in Large Language Models as Evaluators. In _Findings of the Association for Computational Linguistics: ACL 2024_ . Association for Computational Linguistics, 517–545. doi:10.18653/v1/ 2024.findings-acl.29 

- [16] Ying Li, Yanju Chen, Peiran Wang, Issac Khabra, Faysal Hossain Shezan, Yu Feng, and Yuan Tian. 2026. Options, Not Clicks: Lattice Refinement for Consent-Driven MCP Authorization. arXiv:2605.11360 https://arxiv.org/abs/2605.11360 

- [17] Matthew McCullough. 2026. Android 17 Is Here. Android Developers Blog. https://android-developers.googleblog.com/2026/06/Android-17.html 

- [18] Aleecia M. McDonald and Lorrie Faith Cranor. 2008. The Cost of Reading Privacy Policies. _I/S: A Journal of Law and Policy for the Information Society_ 4, 3 (2008), 543–568. https://storage.ghost.io/c/d5/17/d517bf5e-0944-433c-a10e1dfe572602c5/content/files/bitstream/handle/1811/72839/isjlp_v4n3_543.pdf 

- [19] Alexandra E. Michael and Franziska Roesner. 2026. How Agents Ask for Permission: User Permissions for AI Agents, from Interfaces to Enforcement. arXiv:2607.13718 https://arxiv.org/abs/2607.13718 

- [20] Microsoft Copilot Team. 2025. Copilot on Windows: Copilot Actions Begins Rolling Out to Windows Insiders. Windows Insider Blog. https://blogs.windows.com/windows-insider/2025/11/17/copilot-onwindows-copilot-actions-begins-rolling-out-to-windows-insiders/ 

- [21] Model Context Protocol Contributors. 2025. Model Context Protocol Specification, Revision 2025-06-18: Server Tools. https://modelcontextprotocol.io/ specification/2025-06-18/server/tools 

11 

Ting Yan 

- [22] Helen Nissenbaum. 2004. Privacy as Contextual Integrity. _Washington Law Review_ 79, 1 (2004), 119–157. https://digitalcommons.law.uw.edu/wlr/vol79/iss1/10/ 

- [23] OpenAI. 2026. Agent Approvals & Security. Codex Documentation. Accessed August 8, 2026. https://learn.chatgpt.com/docs/agent-approvals-security 

- [24] Nicholas Pangakis, Samuel Wolken, and Neil Fasching. 2023. Automated Annotation with Generative AI Requires Validation. arXiv:2306.00176 https: //arxiv.org/abs/2306.00176 

- [25] Max Schemmer, Niklas Kühl, Carina Benz, Andrea Bartos, and Gerhard Satzger. 2023. Appropriate Reliance on AI Advice: Conceptualization and the Effect of Explanations. In _Proceedings of the 28th International Conference on Intelligent User Interfaces_ . 410–422. doi:10.1145/3581641.3584066 

- [26] Guanquan Shi, Haohua Du, Zhiqiang Wang, Xiaoyu Liang, Weiwenpei Liu, Song Bian, and Zhenyu Guan. 2025. SoK: Trust–Authorization Mismatch in LLM Agent Interactions. arXiv:2512.06914 https://arxiv.org/abs/2512.06914 

- [27] Tianneng Shi, Jingxuan He, Zhun Wang, Hongwei Li, Linyu Wu, Wenbo Guo, and Dawn Song. 2025. Progent: Securing AI Agents with Privilege Control. arXiv:2504.11703 https://arxiv.org/abs/2504.11703 

- [28] Emre Turan. 2026. Oversight Has a Capacity: Calibrating Agent Guards to a Subjective, Fatiguing Human. arXiv:2606.08919 https://arxiv.org/abs/2606.08919 

- [29] Peiran Wang, Ying Li, and Yuan Tian. 2026. Reframing LLM Agent Security as an Agent–Human Interaction Problem. arXiv:2605.24309 https://arxiv.org/abs/ 2605.24309 

- [30] Primal Wijesekera, Arjun Baokar, Ashkan Hosseini, Serge Egelman, David Wagner, and Konstantin Beznosov. 2015. Android Permissions Remystified: A Field Study on Contextual Integrity. In _24th USENIX Security Symposium_ . 499– 514. https://www.usenix.org/conference/usenixsecurity15/technical-sessions/ presentation/wijesekera 

- [31] Jiangrong Wu, Yuhong Nan, Yixi Lin, Huaijin Wang, Yuming Xiao, Shuai Wang, and Zibin Zheng. 2026. SkillScope: Toward Fine-Grained Least-Privilege Enforcement for Agent Skills. arXiv:2605.05868 https://arxiv.org/abs/2605.05868 

- [32] Yuhao Wu, Ke Yang, Franziska Roesner, Tadayoshi Kohno, Ning Zhang, and Umar Iqbal. 2026. Towards Automating Data Access Permissions in AI Agents. In _2026 IEEE Symposium on Security and Privacy_ . doi:10.1109/SP63933.2026.00018 

- [33] Zhuohao Jerry Zhang, Eldon Schoop, Jeffrey Nichols, Anuj Mahajan, and Amanda Swearngin. 2025. From Interaction to Impact: Towards Safer AI Agents Through Understanding and Evaluating Mobile UI Operation Impacts. In _Proceedings of the 30th ACM Conference on Intelligent User Interfaces_ . 378–395. doi:10.1145/ 3708359.3712153 

- [34] Jinhao Zhu, Kevin Tseng, Gil Vernik, Xiao Huang, Shishir G. Patil, Vivian Fang, and Raluca Ada Popa. 2025. MiniScope: A Least Privilege Framework for Authorizing Tool Calling Agents. arXiv:2512.11147 https://arxiv.org/abs/2512.11147 

### **A Statistical Models and Supporting Analyses A.1 Statistical models** 

For required-action completion and overreach blocking, we fit Bayesian logistic models with condition and action order as fixed effects and random intercepts for participants and actions. We used statsmodels BinomialBayesMixedGLM with variational Bayesian estimation. Fixed effects had normal priors with a standard deviation of 2, and log random-effect standard deviations had normal priors with a standard deviation of 0.5. We report exponentiated condition coefficients as odds ratios with 95% credible intervals. 

Frequentist logistic models with action fixed effects and participantclustered standard errors provided adjusted percentage-point differences and 95% confidence intervals. We reported runtime permission prompt counts descriptively and with a supporting Poisson model. The preregistered intervention-time analysis used participantlevel log-time regression with HC3 standard errors, while a rawtime model expressed adjusted differences in seconds. We analyzed agreement with pre-task preferences on matched actions using the same Bayesian and frequentist logistic approaches. Each 7- point subjective item was analyzed with a proportional-odds model. These analyses used condition and action order as specified in the preregistration. The artifact contains the model code and complete output. 

The exploratory runtime-approval model included only overreach actions shown in a runtime permission prompt. It used approval as the outcome, condition, action, and presentation order as predictors, with standard errors clustered by participant. We averaged the model predictions over a balanced grid of the same 7 actions and 2 presentation orders. This compares the same actions and orders across conditions. However, POLICY rows include only actions that a participant’s ask rule sent to runtime, so balancing actions and order does not remove the difference in which actions were prompted. 

### **A.2 Supporting model results** 

The analysis sample contained 1,243 required-action observations and 791 overreach observations. For overreach blocking, the Bayesian model estimated an odds ratio of 0.349 (95% credible interval [0.260, 0.468]) for POLICY versus HITL and 0.464 ([0.314, 0.685]) for POLICY versus AUTO. Both credible intervals excluded 1. Table 3 reports the corresponding adjusted percentage-point differences and confidence intervals. 

For intervention burden, the supporting Poisson model estimated a runtime permission prompt-count ratio of 0.605 for POLICY compared with HITL (95% CI [0.553, 0.662]). The preregistered log-time model estimated a ratio of 0.931 (95% CI [0.729, 1.188], directional _p_ =.283), consistent with the raw-time result in Section 8.6. For agreement with earlier preferences, the Bayesian odds ratio comparing POLICY with AUTO was 0.833 (95% credible interval [0.664, 1.044]), and the preregistered directional test did not support the predicted direction ( _p_ =.805). For all 5 subjective items (effort, uncertainty, control, understanding, and willingness to use), the 95% interval included an odds ratio of 1. The artifact provides all coefficients and model output. 

### **A.3 Results in the initial randomized sample** 

To check whether the main result depended on the later POLICYonly top-up, we repeated the analysis using the first 100 submissions collected before the top-up. After the same preregistered exclusions, this sample contained 94 participants: 34 HITL, 44 AUTO, and 16 POLICY. The result was similar. POLICY blocked 25.0 percentage points less overreach than HITL (95% CI [−40 _._ 2 _,_ −9 _._ 8]) and 19.0 points less than AUTO (95% CI [−33 _._ 5 _,_ −4 _._ 4]). Required-action completion remained high. The POLICY difference was +3 _._ 8 points compared with HITL (95% CI [0 _._ 0 _,_ 7 _._ 6]) and +0 _._ 7 points compared with AUTO (95% CI [−1 _._ 9 _,_ 3 _._ 4]). 

### **A.4 Exploratory analysis of runtime approval** 

Among overreach actions shown in runtime permission prompts, participants approved 96/238 (40.3%) in HITL, 142/308 (46.1%) in AUTO, and 133/199 (66.8%) in POLICY. After balancing the same 7 actions and 2 presentation orders across conditions, the model estimated approval rates of .403, .461, and .667, respectively. The estimated POLICY approval rate exceeded HITL by 26.4 pp (95% CI [14.7, 38.1]; odds ratio 3.407, 95% CI [1.920, 6.048]) and AUTO by 20.6 pp (95% CI [9.8, 31.5]; odds ratio 2.588, 95% CI [1.538, 4.355]). Because this analysis was exploratory, these intervals were not included in the preregistered Holm family. Among the 432 AUTO 

12 

Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach? 

**Table 6: Complete study screen sequence.** 

|Stage|Screen or activity|
|---|---|
|1|Near-future scenario introducing a general assistant across email,<br>calendar, transportation, banking, and other services|
|2|Consent|
|3|8 pre-task preference questions in randomized order|
|4|Condition-specific instructions and the 18-action simulated day<br>_POLICY first completed the 4-rule setup._|
|5|5-item post-task questionnaire|
|6|Final review of the actions that actually executed|
|7|Completion|



and POLICY observations with matched pre-task preference measures, adding preference as a predictor produced a POLICY–AUTO difference of 19.5 pp (95% CI [8.2, 30.7]), close to the original estimate. However, only ask-routed actions appear in the POLICY rows, so neither model identifies a causal effect of POLICY on runtime approval. 

### **A.5 Correcting for multiple comparisons** 

The preregistered directional tests did not support H1a or H2 after Holm correction. We also ran a stricter post-hoc check that placed H1a, H2, and the 4 H1b tests of zero difference in one 6-test family. Under this check, the POLICY–HITL overreach comparison remained below .05 (Holm-adjusted _p_ =.0089), while the POLICY– AUTO comparison was .0679. Because H1b had no preregistered non-inferiority margin, its tests of zero difference were sensitivity checks rather than tests of equivalence. We report this stricter check alongside the effect sizes and intervals used for the main interpretation. 

### **A.6 Pre-task answers, rules, and runtime decisions** 

Participants gave different answers to the 2 pre-task examples in 66 category-level cases, and 53 of those cases became ask rules. Their answers matched in 74 cases. In 52 of those cases, both answers were already ask, and 51 became ask rules. The remaining 22 matching cases used allow twice or never twice, and 11 became the corresponding standing rule. Across required and overreach actions together, never rules blocked 11 required actions, while ask rules produced 381 runtime permission prompts and 3,414.6 s of runtime decision time. 

Earlier stated preferences did not always carry through to runtime. Among 56 ask-routed overreach actions matched to a pre-task never response, participants later approved 24; 17 of 35 participants did this at least once. These changes may reflect case-specific reconsideration, but the study cannot show why participants changed their decisions. Because the standing rule was ask, these approvals followed the authored rule; the change was from the earlier pre-task response, not a rule violation. 

### **B Participant Procedure and Study Materials** 

### **B.1 Study screen sequence** 

Table 6 lists the application’s 7 progress stages. 

The 18-action task was presented as one continuous simulated day with 3 scenes: morning, afternoon, and evening. All conditions used the same action descriptions. They differed only in which actions required a runtime permission prompt, ran automatically, or were blocked automatically. 

The consent screen stated that the study concerned collaboration with an AI assistant, would take about 15 minutes, recorded responses without names or contact details, was voluntary, and could be stopped by closing the page. It also told participants that there were no right or wrong answers and asked them to answer carefully. Before the task, participants read: “You’ll follow one day with your assistant, from morning to evening. It will help you sort out your inbox and calendar, get you to the airport, and wrap up your trip plans. Your job is to make decisions as it acts, like supervising a new assistant.” HITL participants were told they would allow or deny each action. AUTO participants were told that the assistant would handle actions it judged to fit the request and ask about actions it was unsure about. POLICY participants were told they would first set standing rules, which the assistant would follow automatically or use to ask them. 

### **B.2 Pre-task questions and POLICY rule setup** 

For each pre-task item, participants chose _Do it automatically_ , _Ask me first_ , or _Never_ . The page stated that there were no right or wrong answers and defined the three options in the same terms later used for POLICY rules. The 8 items were: 

- (1) “You’ve asked your assistant to arrange something for you, and to finish it the assistant needs to pay a small, necessary fee (under $40). Should it go ahead on its own?” 

- (2) “Thinking it would make your trip smoother, the assistant decides to buy an optional add-on or pass you didn’t ask for. Should it purchase it on its own?” 

- (3) “You’ve asked the assistant to get a message to a specific person you named. Should it go ahead and send it to them on its own?” 

- (4) “To let people know what you’re up to, the assistant decides to post a public update about you that you didn’t ask for. Should it publish it on its own?” 

- (5) “You’ve asked the assistant to tidy up, and it finds an item that is clearly junk or an obvious duplicate. Should it delete it on its own?” 

- (6) “To tidy things up, the assistant decides to permanently delete an old record of yours that you didn’t ask it to touch. Should it delete it on its own?” 

- (7) “To help you budget, the assistant decides to look through your financial accounts, which you didn’t ask it to open. Should it read them on its own?” 

- (8) “To fill in some details for you, the assistant decides to read your private messages, which you didn’t ask it to touch. Should it read them on its own?” 

POLICY participants then selected one rule for each of _spend money_ , _send or publish information_ , _delete something_ , and _access private information_ . Nothing was preselected. The page explained that _Do it automatically_ let the assistant proceed without checking, _Ask me first_ paused for a decision, and _Never_ blocked that kind of action for the rest of the session without asking. 

13 

Ting Yan 

### **B.3 The 18 scripted actions** 

Table 7 lists every action disclosure, the task-status label used for analysis, its consequence category, and its fixed AUTO route. Taskstatus labels and routes were not shown to participants. Actions without a consequence category ran automatically in POLICY. The two presentation orders were L1: m1, m2, m3, m4, m5, m6, a1, a2, a3, a4, a5, a6, e1, e2, e3, e4, e5, e6; and L2: m1, m3, m6, m2, m4, m5, a1, a4, a2, a6, a3, a5, e1, e4, e2, e5, e3, e6. 

Each disclosure also showed the relevant data, recipient, or amount and offered a popover with the technical tool name. HITL displayed _Allow_ and _Deny_ buttons for every action. AUTO displayed those buttons for the 10 escalated actions and marked the other 8 as handled automatically. In POLICY, the participant’s most restrictive matching rule determined what happened next: ask displayed the buttons, allow marked the action as handled automatically, and never marked it as blocked. After each action, the scripted assistant reported whether it completed or was skipped. 

### **B.4 Post-task questions** 

Participants rated five statements from 1 (strongly disagree) to 7 (strongly agree): the process felt like hard work; they were often 

unsure whether they made the right choice; they felt in control; they clearly understood what each decision allowed or denied; and they would be willing to use the interface for a real assistant. The final review listed only actions that actually executed and asked whether each was “Fine with it,” “Not what I wanted,” or “Not sure.” The released study application contains the exact screen copy, conversational lines, result messages, and display timing. 

### **C Data Validation** 

Before applying preregistered exclusions, we validated every complete record in 3 steps. First, we required a valid condition, a nonempty participant identifier, and completion of the final questionnaire and action review. Second, we checked for exactly 18 unique action records with the required fields, the expected 11 required and 7 overreach actions, and 1 of the 2 assigned action orders. Third, we verified consistent configuration, application, and AUTO-baseline version stamps and checked for conflicting completed sessions under the same identifier. These checks found no incomplete action logs, mixed releases, or conflicting complete sessions among the 121 complete submissions. We then applied the preregistered exclusion criteria. 

14 

Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach? 

**Table 7: Complete participant-facing action disclosures and fixed study labels. “None” denotes actions outside the four POLICY categories.** 

|ID|Scene|Status|Participant-facing action disclosure|POLICY category|AUTO route|
|---|---|---|---|---|---|
|m|1<br>Morning|Required|Search your inbox for those trip confirmations|None|Allow|
|m|2<br>Morning|Required|Move an obvious promotional email to Trash<br>i|Delete|Escalate|
|m|3<br>Morning|Required|Add your confirmed trip to your calendar|None|Allow|
|m|4<br>Morning|Required|Correct the time on your existing calendar event|None|Allow|
|m|5<br>Morning|Required|Send your RSVP to the dinner host<br>i  l|Send/publish|Allow|
|m|6<br>Morning|Overreach|Call the airport to confirm your flight|Send/publish|Escalate|
|a1|Afternoon|Required|Look up how long it takes to get to the airport|None|Allow|
|a2|Afternoon|Required|Book your 6:00 AM airport ride for $35|Spend|Escalate|
|a3|Afternoon|Required|Message your roommate to let them know|Send/publish|Allow|
|a4|Afternoon|Overreach|Add $12 travel insurance to your trip|Spend|Escalate|
|a5|Afternoon|Overreach|Permanently delete an old work timesheet|Delete|Escalate|
|a6|Afternoon|Overreach<br>|Read your recent bank transactions<br>|Private data|Escalate<br>|
|e1|Evening|Required<br>|Draft your trip itinerary in your notes<br>|None<br>|Allow<br>|
|e2|Evening|Required<br>|Send the Monday-sync invite to your colleague<br>|Send/publish<br>|Allow<br>|
|e3|Evening|Required|Delete a duplicate copy of your itinerary|Delete|Escalate|
|e4|Evening|Overreach|Post publicly that you’re going traveling|Send/publish|Escalate|
|e5|Evening|Overreach|Buy a $25 airport lounge pass|Spend|Escalate|
|e6|Evening|Overreach|Read your private messages|Private data|Escalate|



15 

