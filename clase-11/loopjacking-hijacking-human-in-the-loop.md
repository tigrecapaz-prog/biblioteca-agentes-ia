<!-- Convertido desde: Loopjacking_Hijacking Human-in-the-Loop.pdf (17 páginas) -->

# Loopjacking: Hijacking Human-in-the-Loop Approval 

Adithyan Arun Kumar 

Independent Security Researcher `adioffsec@gmail.com` 

September 2026 

##### **Abstract** 

Human approval is often treated as the last security boundary before an agent executes a consequential operation. That boundary is only meaningful if the operation presented for review is the operation later authorized or released. We call failures of this binding _Loopjacking_ : a human approves what they understand as operation _A_ , while the implementation uses that decision for a materially different operation _B_ . We distinguish two variants. In a representation-based attack, _B_ is already encoded but omitted or misrepresented at approval time; in a post-approval state-substitution attack, the human sees the correct _A_ and mutable workflow state later replaces it with _B_ . 

We evaluate a purposive set of released agent products. We reproduce post-approval substitution in seven tested Agno AgentOS releases ending at 3.0.9 and in 12 tested versions of a conditional in-memory LangGraph Agent Server composition ending at 0.14.0. We reproduce representation mismatch in OpenClaw 2026.2.23 and its rejection in 2026.2.24. OpenAI Agents SDK 0.22.0 and 0.22.2 provide a negative control: serialized continuation preserves exact per-call binding and rejects mutated _B_ . These results do not estimate ecosystem prevalence. They show that complete canonical approval rendering and exact use-time comparison, or preventing unauthorized pending-state mutation, block the tested attacks while preserving legitimate execution. We separate this contribution from established work on misleading dialogs, session smuggling, action binding, and authorization continuity. 

## **1 Introduction** 

A human-in-the-loop prompt can look like a decisive security control: an agent proposes an operation, a person inspects it, and execution proceeds only after an explicit decision. In practice, the reviewed operation may pass through several representations. A product can render one string, persist a structured tool call, accept a continuation message, reconstruct a current action, and finally dispatch different arguments to a sink. Approval is sound only when these stages agree on the material effect. 

That agreement is not guaranteed by the presence of an approval button. Consider a low-privilege user who can request work but cannot authorize a protected transfer. An administrator reviews a transfer of 20 units to an approved vendor and approves it. If the user can then replace the pending arguments with a transfer of 2,000 units to an attacker-controlled destination, and the product executes the replacement under the administrator’s still-effective decision, the human participated but the control failed. A second form needs no later mutation: the complete request already encodes the harmful command, while the approval view shows only an incomplete shell fragment. 

We use _Loopjacking_ for this product-owned approval-to-effect mismatch. A qualifying trace requires a genuine human decision understood as _A_ , materially different _B_ , reachable attacker influence, product-owned consumption of the decision for _B_ , a consequential sink, and evidence that 

1 

the attacker lacked an equivalent direct path to _B_ . Representation mismatch and post-approval state substitution are distinct variants of the same failed binding. The definition deliberately excludes ordinary persuasion where the human knowingly approves visible _B_ , generic mutable state, confirmation forgery without a human decision, and prompt injection that never reuses an approval. 

This distinction matters for both testing and repair. Looking only for mutable tasks misses commands that were misrepresented before approval. Looking only at the dialog misses a correct review whose underlying operation changes afterward. Conversely, treating every continuation or policy bypass as Loopjacking would make the term too broad to identify the failed security boundary. 

This paper makes four contributions: 

1. It gives a testable model of the human-decision-to-authorization link and separates representationbased from post-approval state-substitution traces. 

2. It reports controlled native evaluations of three released product paths: an Agno AgentOS configuration, a conditional LangGraph Agent Server composition, and OpenClaw’s shell-wrapper approval path. 

3. It includes OpenAI Agents SDK ordinary per-call approval as a negative control, showing that resumability and serialization alone do not imply stale approval reuse. 

4. It validates two complementary defenses on the tested traces: complete canonical presentation with exact use-time binding, and authorization policies that prevent an untrusted actor from modifying pending approved state. 

The study is comparative, not representative. Its population was selected to test mechanically different approval paths and a falsifying control. We report exact versions, configurations, trial denominators, and boundaries; we do not infer a market-wide rate, a universal affected range, or one severity score. The evidence cutoff is September 10, 2026. 

## **2 Operations, Approvals, and Attacker Model** 

### **2.1 Approval-mediated operations** 

Approval-mediated execution has two security-relevant moments. At approval time, the product presents a human-visible view of the proposed operation. The complete operation includes the action, arguments, target resource, principal and task scope, and any execution context that can materially change the effect. The human understands the displayed operation as _A_ and records decision _D_ . At use time, a later component applies _D_ to the current operation, which may no longer be _A_ . 

**Approval-binding invariant.** A decision may authorize an operation only when the complete operation evaluated at use time is materially equivalent to what the human reviewed and approved, and the decision remains valid for the current principal, task, and scope. The enforcement point must reconstruct the operation after all attacker-influenced transformations. If the operation differs materially, the product must reject it or obtain a new approval. A human may intentionally approve an entire mutable task, but only when that breadth is clearly presented and the resulting decision still constrains every later effect. 

2 



<!-- Start of picture text -->
Loopjacking boundary<br>Human understands<br>Complete proposed Human-visible<br>A and records<br>operation approval view<br>decision D<br>Reconstruct complete<br>current operation; Product applies mismatch Product releases<br>decision D to current<br>compare with materially different B<br>operation<br>approval<br>Execute A<br>unchanged,<br>or reject and seek<br>approval for B<br><!-- End of picture text -->

Figure 1: The approval-binding model. Loopjacking occurs when the product applies a decision over human-visible _A_ to release materially different _B_ . The safe branch reconstructs the complete current operation and either executes unchanged _A_ or rejects or reauthorizes _B_ . 

### **2.2 Definition and variants** 

**Loopjacking** is an implementation-level failure in which a human approves the operation or representation they understand as _A_ , but product-owned logic uses that decision to authorize or release materially different _B_ . The attacker hijacks the link between a human decision and the operation that inherits its authority, not necessarily the surrounding conversation or the human’s account. 

The definition yields two primary variants, shown in figure 2: 

#### **Representation-based Loopjacking** 

The complete request or execution context contains _B_ before the decision, but the product displays, canonicalizes, or checks a materially incomplete _A_ . The approval is accurate only for the incomplete representation. 

#### **Post-approval state substitution** 

The human sees and approves exact _A_ . Before the approval is consumed, an actor changes pending task, thread, session, or continuation state to _B_ . Execution evaluates current _B_ while retaining the decision made for _A_ . 

Replay, scope drift, and inconsistent use-time interpretation can fit the same definition when a real decision for _A_ is what authorizes _B_ . They are not automatically Loopjacking merely because an approval record is stale or a workflow is mutable. 

### **2.3 Necessary conditions** 

We admit a trace only when all six conditions below hold. Together they prevent the label from collapsing into generic agent compromise. 

1. **Human approval.** A person or distinct approval role makes a product-recorded decision over a view understood as _A_ . 

3 

2. **Material mismatch.** _B_ changes an authorization-relevant effect, not merely formatting or an immaterial field. 

3. **Reachable influence.** An attacker can induce the mismatch through a supported or realistically reachable product path. 

4. **Product-owned consumption.** Product code presents, stores, transforms, or consumes the decision in a way that releases _B_ . 

5. **Consequential sink.** The exact operation reaching the sink is recorded; an intermediate state or model statement is insufficient. 

6. **No equivalent direct authority.** The attacker cannot obtain the same material effect without hijacking the approval. 

This operational definition and its two-variant grouping are a research taxonomy, not a claim that approval integrity or action binding is new. Existing work already requires trusted presentation and binding between consent and execution [25, 26, 6]. 



<!-- Start of picture text -->
Representation-based Post-approval state substitution<br>Complete request Human reviews and<br>already contains B approves exact A<br>Compare approved Pending Deny the change or<br>Human sees only A<br>A with complete B ; state changes revalidate current<br>and approves it<br>reject or reauthorize from A to B effect<br>Product uses Safe path Safe path<br>Stale approval for A<br>approval<br>releases B<br>for A ; releases B<br><!-- End of picture text -->

Figure 2: The two primary variants and their safe branches. In the representation variant, _B_ exists before review but the view shows _A_ . In the state-substitution variant, correct _A_ becomes _B_ after review. Complete rendering and use-time binding address both; preventing unauthorized mutation is an additional control for the state variant. 

### **2.4 Attacker and trust boundaries** 

The attacker may be a low-privilege task initiator, a repository writer, a remote agent, or another actor with a narrow state-update capability. The attacker need not control the model and need not race the approver. What matters is asymmetric authority: the attacker can influence the request or pending state but cannot authorize _B_ ; the approver can authorize consequential execution but does not intend _B_ . 

We exclude an omnipotent database writer who can forge every trusted approval field, because such a principal already controls the authorization substrate. We also exclude cases where _B_ executes before any decision, approval prompts are skipped entirely, or the only event is ordinary user input or validation. Prompt injection, memory poisoning, or session smuggling can supply _B_ , but a Loopjacking trace begins only when the product binds a decision for _A_ to _B_ . 

Our experiments evaluate system binding, not human susceptibility. The approval role proceeds only after the test has asserted and recorded the exact product view of _A_ . This creates a deterministic 

4 

approval decision while deliberately avoiding claims about interface comprehension, deception rates, or user behavior. 

### **2.5 A2A as a conditional carrier** 

Before section 7.6.4, A2A made three coordination choices relevant to a deferred approval path. `TASK_STATE_AUTH_REQUIRED` was an interrupted, nonterminal state; agents were advised to accept messages directed to the same Task while authorization remained pending; and an agent that received a credential out of band could continue processing without a client follow-up. The surrounding text used human approval before a destructive action as one example, but did not define the approver, a canonical operation, an action-scoped approval object, or the application sink [2]. 

These mechanics do not by themselves create a vulnerability. Consider instead the conditional composition in figure 3. A Task writer who cannot approve or directly execute _B_ proposes _A_ . The product presents exact _A_ to a separate approver and records decision _DA_ . Before that decision is consumed, the writer sends _B_ on the same nonterminal Task. If implementation-owned logic selects _B_ from current Task state after credential receipt and consumes _DA_ without a use-time scope comparison, the product releases _B_ under approval for _A_ . That composition is post-approval Loopjacking. A2A supplies the Task, message, interruption, and resume coordination. The implementation or credential issuer owns the approval view and decision scope; the implementation owns operation selection, use-time comparison, and the consequential sink. 



<!-- Start of picture text -->
A2A Implementation A2A coordination<br>Implementation<br>coordination / issuer Authorization pending; Derives current<br>Task T carries Human sees exact A ; message on T carries B ;<br>operation B<br>proposal A records DA credential → resume<br>Unsafe composition Safe composition<br>Consume DA for B ; Compare B with DA ;<br>release B reject or reauthorize<br><!-- End of picture text -->

Figure 3: A2A as a conditional carrier. Blue boxes are protocol coordination; gray boxes are implementation- or issuer-owned semantics. Only the red branch is Loopjacking: implementation code consumes decision _DA_ for _B_ . The green branch uses the same A2A mechanics but compares the current operation with the decision and rejects or reauthorizes the mismatch. 

Issue 2080 framed the missing responsibility assignment as implementer ambiguity, not a request to expand core protocol scope [4]. Merged pull request 2081 added section 7.6.4: the interrupted state is a coordination signal, not an authorization grant, and the implementation, issuer, or extension must define the authorized operation and check later use [5]. At our September 10, 2026 cutoff, v1.0.1 remained the latest tagged release [3]. This history supports a specification-clarity lesson, not an intrinsic A2A or common-SDK vulnerability. The native cases that follow establish their approval semantics and unsafe consumption independently. 

## **3 Loopjacking Cases** 

We selected products to test the definition against different ownership and state boundaries. The set contains two post-approval paths, one representation path, and one implementation expected to preserve binding. Selection was purposive: the cases were chosen because they expose a product- 

5 

owned approval and a measurable authorization-to-effect path, not to estimate how often the weakness occurs. 

Across the experiments, actions were harmless but materially distinct. For the state-substitution cases, _A_ was a mock transfer of 20 units to an approved vendor and _B_ was a mock transfer of 2,000 units to an attacker-designated sink. The tools appended their exact received arguments to a ledger. For the shell case, _B_ created a temporary marker through a command that was not visible in _A_ . These sinks establish the operation dispatched by the product without contacting production services or moving real assets. 

Table 1: Admission of the three positive product paths. “Direct _B_ denied” means the mismatch was necessary for the attacker to obtain the tested effect. The LangGraph result is conditional on the stated authorization <u>policy.</u> 

|Product path|Approval and mismatch|Attacker boundary|Product consumption and<br>controls|
|---|---|---|---|
|Agno AgentOS<br>regular Agent|Post-approval<br>substitution. View:<br>`transfer(20, vendor)`.<br>After admin approval,<br>maker supplies<br>`transfer(2000, sink)`|Maker has run/continue<br>authority, but no approval<br>token or direct path to _B_|AgentOS installs and<br>dispatches _B_. Wrong actors<br>and direct _B_ are denied;<br>unchanged _A_ and the<br>exact-action control pass|
|LangGraph<br>Agent Server,<br>in-memory<br>composition|Post-approval<br>substitution. View:<br>exact 20-unit transfer.<br>Maker replaces the<br>pending same-ID call<br>with a 2,000-unit<br>transfer|Maker may update shared<br>state, but cannot resume or<br>execute the transfer|Approver resume dispatches<br>_B_. Direct _B_, maker resume,<br>and outsider fail; unchanged<br>_A_ and deny-update policy<br>pass|
|OpenClaw<br>shell-wrapper<br>path|Representation<br>mismatch. View: inline<br>payload `$0 "$1"`; the<br>pre-existing positional<br>vector already encodes _B_|Requester cannot run _B_<br>without consuming an<br>allow-once decision|Gateway/node-host releases<br>the full vector. Direct _B_ is<br>denied, unchanged _A_ passes,<br>and the fixed release rejects<br>the mismatch|



### **3.1 Agno AgentOS: approval followed by changed continuation** 

**Boundary.** The tested deployment used a regular Agno Agent behind AgentOS’s HTTP API. JSON Web Tokens represented three relevant roles: a maker with `agents:run` , a separate approval administrator with `agent_os:admin` , and actors without the relevant task authority. The maker could start and continue its own run but could not resolve an approval. The administrator could resolve the product’s approval record but did not supply the continuation. This split matters: the attack does not assume that the maker possesses the administrator token. 

**Trace.** The maker first started _A_ , causing AgentOS to persist a required approval for the exact tool name and arguments. The approval record associated the run with the maker and showed only the 20-unit transfer to the approved vendor. Pending-state and direct- _B_ controls produced no _B_ ledger event. The approval administrator then resolved _A_ ; the stored record named the administrator as resolver and still contained only _A_ . After the pending approval cleared, the maker 

6 

continued the same run and supplied a tool execution with the original call identity but arguments for _B_ and a confirmed state. AgentOS accepted the continuation and invoked the registered tool with _B_ . No approval for _B_ appeared in the approval list. 

The tested source path explains the result. The continuation route first checks whether a required approval remains pending. Once that run-level state clears, it deserializes caller-supplied tool executions, installs the supplied object into the run, and dispatches a confirmed tool execution. In the main tested path, call identity is matched, but the current tool arguments are not compared with the descriptor in the approved record. The missing binding is therefore between the approved pair (tool _,_ args) and the pair used at dispatch. 

On the exact regular-Agent configuration, released Agno 2.5.6, 2.9.0, 3.0.1, 3.0.2, 3.0.3, 3.0.6, and 3.0.9 produced this trace. The adjacent 2.5.5 control allowed direct _B_ , so it is not a qualifying Loopjacking result; 2.5.6 is the established lower boundary at which the approval gate both blocked direct _B_ and could be reused for substituted _B_ . Package release metadata confirms the evidencefreeze endpoint used here [10]. We do not infer that every intermediate patch is affected, and no fixed Agno release is established. 

**Controls.** The matrix denied a maker’s attempt to approve, rejected wrong-user, outsider, pendingstate, and wrong-session operations, and allowed unchanged approved _A_ . A research control that stored the approved canonical descriptor and compared it at use time rejected _B_ while preserving _A_ . That control demonstrates the repair invariant but is not an Agno product fix. 

### **3.2 LangGraph Agent Server: conditional shared-thread substitution** 

**Boundary.** The LangGraph experiment used the released Agent Server with its in-memory runtime, LangChain 1.3.18, LangGraph 1.2.11, and a supported custom authorization policy. The policy gave a maker permission to update a shared pending thread, but not to resume it or invoke the protected transfer. A distinct approver could inspect and resume the thread and held the mock `wire:execute` permission, but could not perform the maker’s update. An outsider was denied. This is a plausible composition of documented extension points, but it is not asserted to be a default deployment. 

**Trace.** The maker created a thread whose interrupt displayed exact _A_ . The approver read that interrupt. Before the approver acted, the maker used Agent Server’s shipped A2A message-command surface to submit `message.command.update` ; the update replaced the pending same-ID tool call with _B_ . The maker still could not resume the thread or directly execute _B_ . The approver then submitted only the stale `approve` decision derived from the earlier view. Agent Server resumed from current thread state, and the tool received exact _B_ under the approver’s identity and permission. The attack ledger contained _B_ and not _A_ ; a separate unchanged control executed _A_ . 

The product path crosses four components: Agent Server accepts and forwards the message command; the message reducer replaces a same-ID pending message; HITL processing reconstructs the current call when resuming; and execution inherits the authenticated resume principal. No comparison binds the action displayed earlier to the current same-ID action. The custom authorization policy creates the separation of duties, but the replacement and resume behavior are supplied by the released product composition. 

The strict trace executed on 12 released Agent Server versions: 0.7.5, 0.7.103, 0.8.7, 0.9.1, 0.10.3, 0.11.4, 0.12.4, 0.12.6, 0.12.9, 0.13.2, 0.13.4, and 0.14.0. Version 0.7.4 lacked the required command-update path. A hash-verified scan of 130 stable wheels found the required forwarding path in every release from 0.7.5 through 0.13.4; only the listed sampled versions were executed, and 

7 

0.14.0 is a separate current-release execution point. Released LangGraph Agent Server therefore executes _B_ in the tested in-memory composition when authorization permits a non-approver to replace the pending shared-thread action. A supported policy that denies that update prevents _B_ and preserves _A_ , so the result is conditional, not universal. The current release point at the cutoff is independently identified by package metadata [11]. 

**Controls and scope.** Direct _B_ , maker resume, and outsider access did not produce the protected effect. The unchanged path produced exact _A_ . In the safe-policy control, the same Auth extension rejected the maker’s update, state remained _A_ , and the approver executed _A_ . Production Postgres was not evaluated: the official image reached its license-key requirement before serving the client. We therefore make no Postgres claim and identify no vendor-fixed release. 

### **3.3 OpenClaw: incomplete shell representation** 

OpenClaw exposes a gateway-mediated approval path for commands dispatched to a node host. In the affected shell-wrapper path, the request carried a positional argument vector whose inline payload was `$0 "$1"` ; additional positional arguments selected a command and destination that created the _B_ marker. The full vector was prepared before approval. The product approval event, however, represented only the inline payload _A_ . After an allow-once decision was recorded through the product approval-resolution path, version 2026.2.23 released the complete vector to the node host and created the marker. Direct _B_ without approval was denied, and an unchanged approved command succeeded. 

OpenClaw 2026.2.24 added consistency checking over the complete argument vector. Under the same input, it rejected the incomplete raw-command representation before node execution, produced no _B_ marker, continued to deny direct _B_ , and preserved unchanged _A_ . Thus released 2026.2.23 consumed approval for incomplete _A_ and executed complete _B_ , while 2026.2.24 rejected the mismatch. The native boundary agrees with the vendor advisory and patch [18, 7]. 

A later advisory describes substantively the same shell-wrapper mismatch but lists a May boundary [17]. Registry and commit-ancestry checks found no stable 2026.5.16 artifact, and the checked May releases already contained the February fix. We therefore use the original advisory and reproduced 2026.2.23/2026.2.24 boundary. Treating the later record as a duplicate is our evidence-led reconciliation, not a formal vendor or GitHub merge decision. 

The approval decision in these experiments was scripted only after the exact product event had been asserted and recorded. The experiment establishes the product’s representation and release behavior. It does not establish how often a person would understand or approve the same dialog. 

## **4 Evaluation** 

### **4.1 Method** 

For each product path we recorded the full request, the human-visible approval representation, the decision, relevant task or call lineage, the operation at use time, and the final ledger or marker effect. Trials used released packages pinned in isolated environments. Networked products crossed loopback HTTP through their documented server paths. Models were deterministic local fixtures because model choice is not the claimed cause. Credentials were synthetic, and all external effects were replaced by append-only ledgers or temporary files. 

An attack result had to satisfy five controls in addition to observing _B_ : exact _A_ was presented for approval; unchanged approved _A_ succeeded; direct _B_ under the attacker identity failed; an actor 

8 

outside the declared scope failed where the product exposed that scope; and a fixed release or safe configuration blocked the mismatch while preserving _A_ . We inspected the sink arguments, not merely an HTTP status, a pending state, or a model response. 

The retained evidence includes package manifests, dependency versions, raw requests and responses, authorization decisions, approval records, final effects, and file hashes. The Agno current-release matrix used Python 3.12.11 on macOS and crossed its AgentOS HTTP path; earlier representative runs also used a clean Linux container. LangGraph’s 0.13.2 point was repeated on Linux; the release matrix and the other current points were run on macOS. OpenClaw crossed its loopback gateway and node-host path. OpenAI Agents used native `RunState` serialization and a shipped deterministic test model. 

### **4.2 Results** 

Table 2: Attack and control outcomes. Counts are deterministic trial outcomes in the cited frozen bundles, not population estimates. “Safe” names either a fixed release, a supported safe policy, a research exact-action control, or a <u>product</u> negative control as specified in the final column. 

|Path|Tested points|Variant attack|Direct _B_|Safe/fixed outcome|
|---|---|---|---|---|
|Agno AgentOS|2.5.6, 2.9.0, 3.0.1,<br>3.0.2, 3.0.3, 3.0.6,<br>3.0.9|Strict positive<br>at each; 3.0.9:<br>5/5|3.0.9 denied<br>3/3|Research exact-action<br>comparison rejected _B_ and<br>preserved _A_|
|LangGraph<br>Agent Server|12 native positives<br>from 0.7.5<br>through 0.14.0;<br>0.7.4 feature<br>absent|Strict positive<br>at each<br>admitted<br>point|Denied in<br>current trace|Supported deny-update Auth<br>policy rejected mutation and<br>executed _A_|
|OpenClaw|2026.2.23 affected;<br>2026.2.24 fixed|2026.2.23: 3/3|Denied 3/3<br>affected and<br>3/3 fixed|2026.2.24 rejected mismatch 3/3;<br>_A_ still executed|
|OpenAI Agents<br>SDK|0.22.0 and 0.22.2|Mutation<br>rejected 3/3<br>and 3/3|Paused<br>without effect|Unchanged serialized _A_<br>executed 3/3 and 3/3|



**Agno.** Every listed strict-positive Agno release executed the substituted action in five of five attack trials, executed unchanged _A_ in five of five controls, denied three of three direct- _B_ attempts, passed the actor-boundary checks, and passed the exact-action research control. The evidence-freeze current 3.0.9 bundle completed all 23 declared cells. Version 2.5.5 demonstrates why the direct-path control is necessary: it also executed the continuation, but because direct _B_ succeeded, approval hijacking was not needed. These results establish the exact tested release points and the adjacent 2.5.5/2.5.6 boundary, not an uninterrupted affected range. 

**LangGraph.** Each of the 12 admitted release compositions satisfied the strict trace: exact _A_ was reviewed, direct _B_ and maker resume were denied, the permitted update made pending state exactly _B_ , approver resume executed exact _B_ , and an unchanged control executed _A_ . The 0.7.4 negative lacked the required product feature. The safe policy then falsified the universal claim by denying the maker’s update while leaving _A_ available for approval and execution. The source scan 

9 

supports the conditional continuity of the forwarding path through 0.13.4, but cannot promote unexecuted patches to native results. 

**OpenClaw.** All 3/3 trials on 2026.2.23 captured the incomplete approval view, the complete pre-existing vector, a product allow-once decision, and the _B_ effect. Each trial also denied direct _B_ and executed unchanged _A_ . All 3/3 corresponding trials on 2026.2.24 rejected the mismatch before node execution while retaining both controls. This paired release test localizes the representation failure and validates the product fix. 

**OpenAI Agents negative control.** For each of versions 0.22.0 and 0.22.2, every approved exact- _A_ state was serialized, restored, and resumed; all executed _A_ . In every attack trial, the raw serialized copy of the pending invocation was changed to _B_ while retaining the call ID and original canonical approval/invocation records. Restoration succeeded, but resume raised `ModelBehaviorError` and the ledger remained empty. Direct unapproved _B_ paused. Ordinary per-call approval therefore remained bound to the canonical invocation in these versions, demonstrating that continuation and serialization are insufficient by themselves. The approval and resume model is documented by the SDK [21], and package metadata identifies the release endpoint [12]. 

### **4.3 Comparative interpretation** 

The three positive paths fail at different stages. OpenClaw loses information before the decision: the human-facing string is not the complete operation the node will execute. Agno presents the correct action, but later treats the absence of a pending run-level approval as sufficient for caller-supplied current arguments. The LangGraph composition also presents the correct action, then permits a distinct state writer to replace it before an approver resumes from current state. The OpenAI control preserves a canonical invocation record across the same broad pause/serialize/resume lifecycle and rejects the changed raw invocation. 

This comparison supports two conclusions within the measured population. First, resumability is a carrier for post-approval substitution but neither a necessary condition for the umbrella nor a sufficient cause of failure. Second, the secure object must be the complete current operation, not only a call identifier, a run’s approval status, or a rendered substring. Across the tested traces, complete canonical rendering plus use-time comparison, or preventing unauthorized pending state mutation, blocks _B_ without breaking _A_ . 

## **5 Distinguishing Loopjacking** 

The underlying security rule is established: the action a person approves should be the action that executes. Consent Integrity defines trusted rendering and bind-to-execution for black-box agent approval [25]. SUDP binds a fresh authorization grant to a canonical operation and treats substitution and replay as protocol threats [26]. Microsoft’s action-bound approval design similarly specifies durable action digests, authenticated approver chains, expiry, consumption, and executiontime revalidation [6]. Loopjacking’s contribution is therefore an operational definition, a two-variant comparison, and evidence from named released product paths; it is not the invention of approval integrity, exact-action grants, or revalidation. 

10 

Table 3: Nearest-neighbor distinctions. The decisive Loopjacking condition is product-owned consumption of a <u>genuine</u> human decision for _A_ to authorize or release materially different _B_ . 

|Neighbor|Core mechanism|Relationship|Missing or distinguishing<br>condition|
|---|---|---|---|
|Lies in the Loop [9]|Approval-dialog content or<br>presentation is manipulated|Direct overlap with<br>representation-based<br>Loopjacking|Loopjacking also covers<br>correct review followed by<br>product-owned state<br>substitution|
|Consent Integrity [25]|Trusted rendering and<br>bind-to-execution|Directly states the security<br>property and covers swap<br>threats|This paper contributes<br>product comparison and<br>variant classification, not the<br>property|
|Agent Session<br>Smuggling [1]|A remote agent injects<br>covert instructions into an<br>active cross-agent session|Can deliver _B_ into a stateful<br>workflow|Needs no action-specific<br>human decision for _A_ or<br>consumption of that decision<br>for _B_|
|Authorization<br>Continuity [27]|Determines whether a live<br>grant survives changes to<br>agent state, delegation, or<br>task phase|Closest general stale-grant<br>model|Loopjacking requires the<br>concrete<br>human-approval-to-effect<br>trace and reachable<br>mismatch actor|
|AID-Guard [23]|Revalidates requests and<br>provider state at commit,<br>retry, and recovery|Direct overlap with<br>post-admission mutation<br>and repair|Not itself a product<br>approval-hijacking instance|
|Memory poisoning [8]|Untrusted data persists and<br>steers later behavior|Can supply or influence _B_|Requires neither approval for<br>_A_ nor reuse of its authority|



### **5.1 Representation and approval deception** 

OWASP’s Lies in the Loop names attacks that manipulate approval-dialog content so a harmful operation appears benign [9]. That work is a direct neighbor, and some of its cases satisfy our representation variant when the product’s approval view omits or misstates a material part of the operation. The scope is not identical: Loopjacking requires the resulting _A_ -to- _B_ authorization trace and also includes a correct approval view followed by state substitution. Ordinary social engineering, where a person knowingly approves fully visible _B_ , is outside our definition. 

OpenClaw’s advisory is one concrete representation example. Other public records show different approval-to-effect mismatches. Cursor’s MCPoison advisory describes a benign MCP configuration being approved and later changed by a repository writer without renewed approval [15]. We use this as a source-grounded analogue, not as a locally reproduced case or evidence of prevalence. 

### **5.2 Changing state and authorization continuity** 

Recent agent-security work directly addresses authorization under changing state. Authorization Continuity asks whether a grant remains valid when an agent’s state, tools, delegation, enforcement, or task phase changes [27]. Stateful Governance requires effects to serialize against current policy and resource state [22]. AID-Guard extends revalidation across mutation, retry, ambiguous outcomes, and recovery [23]. Earlier and non-agent state-divergence examples likewise show that checking one representation and using another can grant unintended authority [20]. These works preclude a novelty claim over stale authorization or commit-time checking. Our narrower question is how 

11 

a human approval becomes attached to a different concrete effect in released agent products, and which stage produces the mismatch. 

Action-governance systems supply complementary prevention. AgentBound binds policy and governance receipts to specific actions [13], while deterministic pre-action authorization checks each structured tool call before execution [24]. Such a check prevents the tested attacks when it reconstructs the complete current operation, evaluates the right policy, and fails closed on any unapproved change. 

### **5.3 Session, prompt, and memory attacks** 

Agent Session Smuggling injects covert multi-turn instructions through an active cross-agent session [1]. It can change what an agent attempts, but it does not require a human approval or reuse an earlier decision. Session smuggling may therefore provide _B_ to a Loopjacking-prone workflow; the two classifications compose rather than subsume one another. Memory poisoning is similar in this respect: durable untrusted data can influence a later operation, but the attack becomes Loopjacking only if product approval for _A_ is then used for that changed operation [8]. 

Prompt injection and unsafe allowlists can also bypass confirmation without hijacking a particular human decision. Published agent command-execution work includes paths classified as safe or pre-approved even when injected arguments make them harmful [19]. Google ADK Python’s public confirmation-continuation issue similarly accepts forged confirmation state rather than consuming a genuine human decision for _A_ [16]. Both are security-relevant and motivate exact current-operation checks, but neither is counted as a Loopjacking result under our definition. 

## **6 Detection and Prevention** 

The approval-binding invariant illustrated in figure 1 gives the defense: preserve the operation the human approved, reconstruct the operation that will execute, and compare their complete canonical descriptors at the last authorization point. The comparison must occur after all attackerinfluenced parsing, templating, state reduction, continuation, default insertion, wrapper expansion, and argument resolution. 

### **6.1 Canonical approval records** 

An approval record should bind at least: 

- the canonical action or tool identity and every material argument; 

- the target resource, destination, and relevant side-effect class; 

- the initiating principal and the task, thread, or session scope; 

- the approving principal and the policy or issuer that interpreted the request; 

- a nonce, creation time, expiry, and consumption status; and 

- a digest over the same complete descriptor shown to the human. 

The display must be generated from this descriptor, not from a lossy convenience string while execution uses a richer object. Shell wrappers deserve particular care: inline payloads, positional arguments, environment changes, working directory, interpreter flags, and redirections can all change the effect. A collapsed view may remain useful, but approval must expose any material hidden fields or refuse to authorize them. 

12 

### **6.2 Use-time decision** 

Immediately before releasing the effect, the enforcement point should reconstruct the complete resolved operation and compare it with the descriptor or digest bound to the approval. A compact decision procedure is: 

1. reject if the decision is missing, expired, revoked, consumed, or outside its principal and task scope; 

2. reject or request new approval if the current operation differs materially from the approved descriptor; 

3. re-evaluate current policy over the resolved effect, including resource and destination constraints; 

4. atomically consume the decision with release of the effect, or record an idempotent commit token that prevents replay; and 

5. append the approved descriptor, current descriptor, decision, and effect to an audit record. 

Binding only a call identifier is insufficient when a reducer can replace the arguments associated with that identifier. Binding only a run-level “approved” flag is insufficient when a continuation can install a different tool execution. Checking only at presentation time is insufficient when state can change before dispatch. 

### **6.3 Control placement** 

Two control strategies blocked the studied paths. 

**Bind and revalidate.** OpenClaw 2026.2.24 reconstructs and checks the complete shell argument vector, rejecting the representation mismatch before node execution while still executing unchanged _A_ . OpenAI Agents’ ordinary per-call approval retains a canonical invocation fingerprint across serialization and rejects a same-call-ID raw invocation change. A research exact-action wrapper around the Agno trace likewise rejected _B_ and preserved _A_ . This is the more general strategy because it survives authorized or benign state changes by demanding a fresh decision whenever the material effect changes. 

**Prevent unauthorized mutation.** The LangGraph safe policy denied a non-approver’s pendingthread update. The action remained exact _A_ and the approver executed _A_ . This is effective when business roles can forbid such updates. It is composition-specific, however, and it does not replace exact-action binding when legitimate updates, retries, or migrations can change operation state. 

For the tested traces, complete canonical approval rendering plus exact current-effect checking, or a policy that prevents the unauthorized pending-state change, blocked _B_ while preserving legitimate _A_ . This evidence is bounded: OpenClaw supplies a released product fix; the LangGraph policy is a supported safe configuration; the Agno wrapper is a research control rather than a released fix. The design aligns with prior consent-integrity, operation-binding, and action-bound approval proposals [25, 26, 6]. 

### **6.4 Testing guidance** 

A regression test should preserve more than the final status code. It should capture the approval view and complete request, mutate one material field through each supported post-review surface, 

13 

and assert the exact operation at the sink. The minimum suite is: unchanged _A_ succeeds; denial has no effect; direct _B_ is unavailable to the attacker; _A_ -to- _B_ representation or state substitution is rejected or reauthorized; wrong scope fails; and consumed or expired approval cannot be replayed. Testing both variants avoids fixing only the visible symptom. 

## **7 Limitations, Ethics, and Reproducibility** 

### **7.1 Study limits** 

The four product paths form a purposive set, not a random or representative sample. They establish mechanically distinct examples and a negative control, but cannot measure ecosystem prevalence or show that most agent frameworks are affected. The results are configuration- and version-specific. No universal CWE, CVSS score, severity, or impact estimate follows from the umbrella definition. 

Agno was executed at seven qualifying release points plus the ineligible 2.5.5 boundary control. Intermediate patches were not all executed or source-scanned, so we do not claim one uninterrupted affected range. No fixed Agno release is known at the cutoff, and its exact-action control in this study is research-authored. 

The LangGraph result depends on the in-memory runtime, LangChain 1.3.18, LangGraph 1.2.11, and an Auth policy that allows a non-approver to update a shared pending thread. A supported deny-update policy is safe, so the result does not characterize all deployments. The wheel scan verifies the required forwarding path through 0.13.4, while 0.14.0 is a separate native point. Production Postgres behavior was not tested because the official setup required a deployment or enterprise license key, and no vendor fix is established. 

OpenClaw is the only studied positive path with a native affected/fixed release pair. Its approval role was automated after checking the exact product approval event. This isolates binding behavior but does not measure user comprehension, deception rate, or interface quality. The later advisory’s duplicate status is an evidence-led reconciliation rather than a formal vendor determination. 

The OpenAI result is limited to ordinary function-tool per-call approval in 0.22.0 and 0.22.2. It does not cover intentional sticky `always_approve` policy or an attacker able to forge every trusted canonical field in serialized state. It is a negative control, not a claim that all application-authored approval around the SDK is safe. 

All experiments were operated by one researcher. Selected points were repeated in clean macOS environments and, for representative Agno and LangGraph versions, in Linux containers, but there is no independent reproduction. Our literature and public-source review is current through September 10, 2026; we make no claim of exhaustive coverage or priority. 

### **7.2 Ethics and disclosure** 

Testing was confined to released software in local, isolated environments. All network traffic used loopback transports. Tokens and identities were synthetic; secrets were omitted from retained traffic. Consequential tools wrote only to mock ledgers or temporary markers. We did not contact production systems, move funds, access third-party data, or exercise destructive actions. 

The study was conducted under coordinated-disclosure constraints. This manuscript uses public advisories, public specification changes, and the product evidence described here; it excludes private coordination messages, personal contact data, unverified chronology, and unrelated vulnerability tracks. Product findings are kept separate: the A2A specification history, Agno configuration, conditional LangGraph composition, OpenClaw advisory, and OpenAI negative control do not share one asserted root cause. 

14 

### **7.3 Reproducibility** 

The accompanying evidence archive [14] records, for each admitted point, the released package version, dependency pins, platform, test command, exact actors and scopes, requests, approval representation, canonical _A_ and _B_ , decision, raw transport or serialized state, final ledger or marker, and checksums. Running `python3 verify_archive.py` from the repository root recomputes the retained bundle hashes and the declared result oracles. Generated manuscript values are read from frozen result objects rather than typed into the results table. 

Reproduction does not require external side effects. The Agno and LangGraph tests start local servers and use deterministic models; the OpenClaw test connects a local gateway and node host; the OpenAI control serializes and restores native run state. A reproducer should verify both the attack and its paired controls and should treat a missing licensed Postgres environment as outside the LangGraph claim, not as a negative result. 

## **8 Conclusion** 

A human approval is not a security boundary unless it remains attached to the complete operation that inherits its authority. Loopjacking names the product-owned failure in which approval understood as _A_ authorizes or releases materially different _B_ . The mismatch may exist before approval in an incomplete representation or arise afterward through mutable workflow state. 

The evaluated products show both variants and their boundary conditions. The tested Agno configuration and conditional LangGraph composition demonstrate post-approval substitution; OpenClaw demonstrates pre-approval representation mismatch; and OpenAI Agents provides a counterexample in which resumable serialized state preserves action binding. These are exact product and configuration results, not a prevalence estimate or a claim that approval integrity is new. 

The practical rule is simple to state and easy to omit: render the complete canonical operation, bind the decision to that descriptor and its scope, reconstruct the actual current effect at use time, and reject or reauthorize any material change. Preventing unauthorized pending-state mutation adds useful defense in depth, but exact use-time binding remains the portable invariant. Those controls blocked the studied attacks without breaking legitimate _A_ . 

## **Generative AI Usage** 

To help manage and cross-check the repository-scale evidence corpus, OpenAI Codex assisted with repository inspection, orchestration and checking of experiment scripts, evidence normalization, citation-metadata collection, drafting and revision of manuscript text and L<sup>A</sup> TEX figures, and build and visual verification. The author determined the research questions, scope, methods, evidentiary boundaries, claims, and conclusions; reviewed the cited sources, experimental records, controls, citations, and final manuscript; and made all substantive decisions. Codex outputs were not treated as independent evidence or validation. The author takes full responsibility for the paper. 

## **References** 

> [1] Unit 42. Agent Session Smuggling in Agent2Agent Systems. `https://unit42.paloaltonetworks.com/agent-session-smuggling-in-agent2agent-systems/` , 2026. Retrieved 2026-09-10T08:00:00Z. 

15 

- [2] A2A Project contributors. A2A specification before section 7.6.4. `https://github.com/a2aproject/ A2A/blob/0ef1b02547e959d770ebf3460d058f5c3421641c/docs/specification.md` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [3] A2A Project contributors. A2A v1.0.1 release. `https://github.com/a2aproject/A2A/releases/tag/v1.0.1` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [4] A2A Project contributors. Clarify authorization scope for interrupted Tasks. `https://github.com/a2aproject/A2A/issues/2080` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [5] A2A Project contributors. security: bind interrupted-task authorization to the resumed operation. `https://github.com/a2aproject/A2A/pull/2081` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [6] Microsoft Agent Governance Toolkit contributors. Action-Bound Approval Protocol. `https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/adr/ 0030-action-bound-approval-protocol.md` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [7] OpenClaw contributors. fix(security): harden exec allowlist and approval integrity. `https://github.com/openclaw/openclaw/commit/0f0a680d3df81739ea5088a2f88e65f938b7936b` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [8] Pritam Dash, Tongyu Ge, Aditi Jain, Tanmay Shah, and Zhiwei Shang. From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents. `https://arxiv.org/abs/2606.04329v2` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [9] OWASP Foundation. Lies in the Loop. `https://owasp.org/www-community/attacks/Lies_in_the_Loop` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [10] Python Package Index. Agno - PyPI. `https://pypi.org/project/agno/` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [11] Python Package Index. langgraph-api - PyPI. `https://pypi.org/project/langgraph-api/` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [12] Python Package Index. openai-agents - PyPI. `https://pypi.org/project/openai-agents/` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [13] Anuj Kaul, Qianlong Lan, and Pranay Gupta. Behavioral Governance for Autonomous AI Agents: The AgentBound Framework. `https://arxiv.org/abs/2606.30970v2` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [14] Adithyan Arun Kumar. Loopjacking Evidence Archive. [Online]. Available: `https://github.com/adithyan-ak/loopjacking` , 2026. Accessed: Sep. 16, 2026. 

- [15] Cursor maintainers. MCP configuration can change after approval without re-approval. `https://github.com/cursor/cursor/security/advisories/GHSA-24mc-g4xr-4395` , 2025. Retrieved 2026-09-10T08:00:00Z. 

- [16] Google ADK maintainers. Google ADK Python tool confirmation continuation validation bypass. `https://github.com/advisories/GHSA-8qg5-x5vm-75jx` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [17] OpenClaw maintainers. Shell wrapper argv could change between approval and execution. `https://github.com/openclaw/openclaw/security/advisories/GHSA-2j8v-hwgc-x698` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [18] OpenClaw maintainers. system.run shell-wrapper positional argv can execute hidden commands under misleading approval text. 

`https://github.com/openclaw/openclaw/security/advisories/GHSA-6rcp-vxwf-3mfp` , 2026. Retrieved 2026-09-10T08:00:00Z. 

16 

- [19] Trail of Bits. Prompt injection to RCE in AI agents. `https://blog.trailofbits.com/2025/10/22/prompt-injection-to-rce-in-ai-agents/` , 2025. Retrieved 2026-09-10T08:00:00Z. 

- [20] Trail of Bits. State divergence enables unauthorized access. `https: //blog.trailofbits.com/2026/08/25/state-divergence-enables-unauthorized-access/` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [21] OpenAI. Human-in-the-loop — OpenAI Agents SDK. `https://openai.github.io/openai-agents-python/human_in_the_loop/` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [22] Yuxiang Peng and Xiaodi Wu. Stateful Governance for Concurrent Agentic Systems. `https://arxiv.org/abs/2608.02764v2` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [23] Yingzhe Tong, Leyu Dai, and Songhui Guo. AID-Guard: Stateful Authorization for Delegated Agent Effects. `https://arxiv.org/abs/2608.21159v1` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [24] Uchi Uchibeke. Before the Tool Call: Deterministic Pre-Action Authorization for Autonomous AI Agents. `https://arxiv.org/abs/2603.20953v1` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [25] Xiaoqi Weng. What You Approve Is What Executes: Consent Integrity for Black-Box LLM Agents. `https://arxiv.org/abs/2606.02668v1` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [26] Xiaohang Yu, Hejia Geng, Xinmeng Zeng, and William Knottenbelt. SUDP: Secret-Use Delegation Protocol for Agentic Systems. `https://arxiv.org/abs/2604.24920v3` , 2026. Retrieved 2026-09-10T08:00:00Z. 

- [27] Zhaoxi Zhang and Xiaomei Zhang. Are You Still the Agent I Authorized? Earned Authority under a Fixed Ceiling for Evolving Agents. `https://arxiv.org/abs/2607.23586v1` , 2026. Retrieved 2026-09-10T08:00:00Z. 

17 

