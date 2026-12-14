<!-- Convertido desde: AI Agents Push Humans Out of the Loop (2026).pdf (22 páginas) -->

**AI Agents Push Humans Out of the Loop** 

**Margaret Mitchell Avijit Ghosh Samir Passi** Hugging Face Hugging Face Data & Society 

# **Abstract** 

AI agents pose significant risks as they are granted increasing autonomy. A commonly proposed solution is human oversight and keeping a “human in the loop”, but this is not a simple solution: Not only do current approaches to AI agent design impede effective human oversight, but the cognitive capacities required for it are also themselves degraded by extended use of AI systems. This position paper argues that **current approaches to the development and deployment of AI agent systems do not support effective human oversight – they contribute to its degradation** . To address this, a top priority in the advancement of AI agents should be supporting the situated goals and cognitive requirements of effective human oversight, treating the human needs of overseers at the same level of importance as AI agent capability. To put this idea into practice, we connect work on automation and human-computer interaction to AI agent processes, outlining design-level affordances and organizational protocols that (1) support overseers in exercising critical judgement and (2) counteract the skill atrophy that arises from extended use of automation. We urge developers and deployers to adopt these or similar approaches. Without explicit support for the cognitive demands of effective human-agent interaction, AI agent systems will continue to passively incentivize the degradation of the very human skills they rely on. 

# **1 Introduction** 

From healthcare to enterprise, a common recommendation for automated assistance is to have a “human in the loop” who supervises system processes [120, 8, 28]. This recommendation captures the intuition that automated systems introduce risks that can be managed with meaningful oversight. Governance frameworks have formalized this view, stipulating that humans using high-risk AI systems must maintain meaningful control and make final decisions [94, 80, 35]. With the recent rise in AI-automated workflows and agentic AI, policymakers, developers, and deployers have converged on the practice of human oversight as a priority in service of multiple goals: Preventing harmful operations [72, 80, 108, 69], operationalizing ethical priorities [41, 92, 69], and ensuring legal compliance [16, 80, 110, 72]. 

However, the presence of an overseer does not entail reliable oversight [52, 109, 69, 81]. _How_ to ensure this oversight is effective and reliable is underexplored in the design of current AI agent systems, and whether appropriate human oversight is even possible in a given system is rarely questioned.<sup>1</sup> Although human oversight should be a joint effort between AI builders, deployers, and users [59], the onus of oversight currently falls almost entirely on users. Industry guidelines, policy recommendations, and interface messages in AI applications encourage users to “audit” outputs, “review” claims, “prevent” harm, and “double-check” for mistakes [35, 9, 23, 84, 48, 82, 85, 4]. But the mechanisms users would need to do this effectively are virtually absent [115, 33, 88]. 

Addressing this “intellectual blind spot” [29] is urgent. At the same time that AI agent systems have increasingly been deployed at scale, self-reports have documented the difficulty in maintaining active engagement as an overseer, and research across multiple domains has uncovered serious negative 

1Notable counterexamples include [52, 95, 109, 115, 88, 69, 25]. 

impacts on critical thinking skills resulting from extended use of automated systems. We therefore urge the community to prioritize this issue and take the position that **current approaches to AI agent development and deployment are detrimental to providing effective human oversight** . 

To address this, we advocate for a two-pronged solution of **cognitive scaffolding** , provided by developers and deployers. _Developers_ must create and implement processes for AI agent runtimes that support the cognitive requirements of effective oversight, including strategic points of friction and interfaces that maintain and/or help regain users’ situational awareness during and after agent operation. _Deployers_ must institute organizational protocols that stimulate critical engagement, including trainings on recognizing signs of fatigue, rotation policies that safeguard oversight attention, and processes that preserve domain skill. 

**Paper Structure.** The rest of this paper is organized as follows. Section 2 defines fundamental concepts relevant to our position and explains the importance of human oversight for the safe deployment of AI agent systems. Section 3 documents how current approaches to AI agent oversight are inadequate and can be actively detrimental to a human’s ability to appropriately oversee. Section 4 examines how cognitive degradation results from continued use of automated systems and explains how this further hampers the ability to provide reliable oversight. In Section 5, we offer concrete solutions for developers and deployers to support appropriate active user engagement as they interact with and oversee AI agent systems. Section 6 engages with alternative views, addressing prevailing wisdom and norms in the development and deployment of AI agents. Finally, Section 7 concludes by arguing that human oversight, far from being a simple add-on for safety, requires deep engagement with the requirements of human attention and critical analysis. 

# **2 The role of human oversight** 

Effective human oversight is critical for the operation of AI agents because agents can take actions whose consequences are wrong, costly, or irreversible. And yet, AI systems make errors at rates and in patterns that cannot be detected from output review alone [10, 88, 101, 17, 66], motivating human supervision that is more deeply integrated into system processing. AI agents are also designed to be flexible across different uses and contexts without needing step-by-step instructions for every use case; pre-deployment testing protocols thus cannot address all possible AI agent action sequences and failure modes. This means that assessment of the appropriateness of AI agent operations is required in real time, during system execution. This burden is compounded by the cost of agentic evaluation itself: comprehensive pre-deployment testing of multi-step agent behavior is substantially more expensive than evaluating single-turn systems, making reliable coverage economically infeasible for most deployers [46]. We now describe how this oversight is situated in current AI agent practice and trace how its difficulty has escalated as the capabilities of AI systems have advanced. 

## **2.1 The human in the loop** 

_Human oversight_ refers to mechanisms through which humans monitor, validate, intervene in, or override automated system behavior. As AI systems have become ubiquitous, the need for human oversight has been stressed as key to safe deployment. For example, the EU AI Act mandates effective human oversight as a primary risk mitigation strategy, stressing the need for overseers to monitor for anomalies, remain vigilant to automation bias and overreliance, interpret outputs, intervene, reverse, override, and disregard system outputs [35]. Commercial generative AI providers disclose that the system can make mistakes and so encourage users to check responses and important information [50, 51, 4, 85]. Consulting agencies recommend continued oversight that establishes anchors for accountability throughout autonomous processing [64, 73]. 

A common approach for human oversight is **human-in-the-loop (HITL)** , a development and deployment approach where people actively participate in a system’s operation by providing feedback, validating output, making decisions, or labeling data. As AI systems have been deployed at scale to execute multi-step workflows with some level of autonomy, several distinct lineages of HITL have converged: The human in the loop must prevent unintended harm (aviation lineage [7, 97]) and authorize consequential actions (autonomous weapons lineage, [26, 119, 94, 62, 22]), and their interactions can be used for further model training (machine learning lineage [98, 1]). 

2 

## **2.2 The evolution of system sophistication** 

In conventional discriminative AI systems, the focus of oversight was on the AI output, such as a prediction or a risk score, with the main goal being to ensure its correctness [2, 53]. As techniques were developed to increase prediction accuracy, _explainability_ of what the system was doing became noticeably harder [56], motivating work on system designs where user trust can be appropriately calibrated [60]. More recent Generative AI (GenAI) systems have made oversight substantially more complex [71, 24]: Overseers must process voluminous outputs generated faster than they can meaningfully review them. They must catch hallucinations [74] and grapple with capability unpredictability [71, 121]: As model size has grown, capabilities have appeared that were neither explicitly programmed nor anticipated, that do not work reliably and that exhibit new failure modes. 

Agentic AI introduces further complexities. Unlike basic GenAI systems such as chatbots that are limited to producing a single output in response to a user query, AI agents expand GenAI by carrying out multiple steps without explicit human programming or direct human involvement, introducing new levels of opacity. Decreased need for human specification and increased flexibility in how to operate heighten the risk of unforeseen consequential actions that affect critical systems and protected data while further obscuring what an overseer must address. 

For example, agents may silently edit or delete files, exfiltrate sensitive information, exploit software vulnerabilities, enact financial transactions, or make private data public. Agentic pipelines involve multiple model-driven roles (planners, executors, evaluators) whose interaction can obfuscate critical information before a user sees an output. AI agent “tool use” exacerbates the problem through **tool hallucination** [90, 123]: Generating misleading or incorrect tool information that is seemingly plausible but difficult to verify, such as fabricating non-existent tools, invoking real tools with incorrect parameters, or misreading tool outputs. Consequences from these actions then cascade through multi-step plans. Related to our position, [123] find that the current focus on improving “reasoning” amplifies tool hallucination, making the human oversight problem even harder. Agents also exhibit behavioral unpredictability during operation, acting in ways their developers did not anticipate and, in some cases, producing misleading information tailored to the user [19, 21]. These challenges are further magnified by _multi-_ agent systems: When several agents work together on tasks managed by an orchestrator, failures can arise from inter-agent misalignment, when an agent fails to provide necessary information or to request needed information from another agent [15]. 

# **3 The oversight oversight: What current AI agent oversight discussions miss** 

Despite the broad recognition of the importance of human oversight, there is limited recognition of the deep complexities of ensuring oversight is reliable, effective, and appropriate for the needs of both the system and the overseer. Decades of research have established how to account for human needs in system design (e.g., [12, 61, 57, 2]), contributing to systems that are reliable, safe, and trustworthy [104]. Yet AI agent development largely measures success through task outcomes such as speed, accuracy, and throughput [29], treating human oversight as a separate consideration independent of the quality of the system. A notable exception to this norm, [88] argues how and why the current approach to “transparency” in agentic systems is incompatible with effective oversight; their sociotechnical perspective is most similar to our position, and we extend it with a focus on technical solutions and long-term challenges. In this section, we document how the design of AI agent systems dictates the nature of human oversight, and how it falls short. 

**The amount of content relevant to an overseer is massive.** Effective supervision of an AI agent requires maintaining an appropriate mental model [67, 60] of a large and heterogeneous stream of information generated during execution. This includes the agent’s “chain-of-thought” – its naturallanguage reasoning traces as it works towards goals – along with the tools it selects, the arguments it passes, the plans it makes, its exchanges with other modules, and the content it produces. These details are dense, lengthy, and distributed across components that can change or disappear, making comprehension and review difficult. Questions that on their surface may seem straightforward, such as why an agent chose a tool, modified a plan, or altered course, can be effectively unanswerable in practice [78]. Real-time observation can help spot mistakes early [27, 101], but the cognitive demands of comprehending rapid, dynamic agentic information often exceed users’ ability to keep up [39, 88]. 

3 

**The user must play multiple roles simultaneously.** They must leverage the system for their own goal while also providing permissions for actions during agent operation [6, 83, 55, 103, 25], assessing the accuracy of the agent’s selections, evaluating the safety and appropriateness of each step, and foreseeing potential ramifications. In practice, users find themselves repeatedly approving prompts the agent surfaces to continue its processing [72, 68, 113], leading to “approval fatigue”, in which users stop paying close attention to what they are approving [5, 40, 30]. 

**The cognitive demand is substantial.** Formal characterizations of the user’s shifting role as AI systems increase in autonomy (e.g., [87, 38, 77]) miss the cognitive demands each shift imposes: As the user is further relegated to a role of “approver”, effective oversight requires assessing each decision point as a task expert, anticipating and guarding against unintended outcomes, tracking the agent’s multi-step plan, and maintaining a mental model of its goals, current execution state, and prior actions – a working memory and situational awareness load that current interfaces are not designed to support [25]. That same blind spot appears in governance: The recommendations for human oversight in the EU AI Act are applicable only if the human overseer maintains reliable cognition, attention, and skill; missing that the system itself might be eroding those very capacities. 

**Current oversight affordances are poorly designed.** Vendor frameworks acknowledge that supporting effective oversight requires thoughtful design, but overlook user needs: Anthropic emphasizes user control through front-loaded input and agent-initiated re-engagement [3]. Salesforce [93] and AWS [72] discuss HITL roles but not human tendencies during sustained engagement. “Human-inthe-loop" is only a meaningful solution if the human can independently see into the loop. 

**Human cognition follows patterns that can inform oversight design.** Taken together, these issues are part of a pattern pointing to a solution. Current AI agent design centers the _agent_ : Systems are built to surface their own processing to the user on their own terms [88]. Effective oversight requires centering the _user_ : They must be able to understand and maintain focus. Cognitive science provides guidance on how to support this. Notably, **dual-process theory** posits that humans use one of two primary reasoning methods in decision making: quickly and automatically, employing basic heuristics (“System 1 thinking”); or slowly and deliberatively (“System 2 thinking”) [34, 36, 63] – a necessary mode for the critical analyses needed for effective oversight. When decisions are routine, System 1 predominates [114], and early evidence suggests that this is the dominant mode of engagement with AI agent coding systems [14, 25]. Yet people do not easily switch from System 1 to 2 mid-task [75, 124, 114, 10]; affordances for their cognitive needs must be provided. 

# **4 The irony of automation** 

Re-examining conventional thinking on AI agent development and deployment is increasingly urgent because it is quickly becoming clear that continued used of AI agent systems delegates humans’ epistemic agency, leading to cognitive degradation, skill atrophy, and ultimately destroying oversight capability. We now describe these phenomena. 

## **4.1 Critical skills degrade** 

Studies on sustained AI use document negative effects on cognitive capacities required for oversight: “deskilling” (skill atrophy) and “intuition rust" [11, 29], decreased critical and analytical thinking [125], reduced vigilance and pattern recognition needed to recognize abnormalities or catch mistakes [11, 32], and overreliance [10, 125]. Recent terminology has crystallized additional patterns: “cognitive dependence" [44], “cognitive debt" [65], and “cognitive surrender" [102]. 

These effects are due in part to requirements of critical thinking that are unmet in current system design. Using increased automation means fewer occasions for truth-seeking, evidence-seeking, considering multiple perspectives, skepticism, and the iterative work of building knowledge [99, 125]. Over time, users find that they offload cognitively demanding tasks that are critical for understanding situations, hindering their ability to adequately assess situations [49]. (Humorously captured in Figure 4.) The cognitive cost is measurable: A recent study found that participants who used an LLM for essay writing had significantly decreased brain connectivity [65]. 

Diminishing critical thinking ability is particularly worrisome in the context of novices learning new tasks, where the ability to develop appropriate reasoning skills is blunted [125]. Users may never fully develop the foundational skills needed to be effective or become experts on tasks they use AI 

4 

agents for [11] — a particular concern given that robust domain knowledge is a prerequisite for effective intervention in dynamic systems and for taking over manual operations when automation fails [32]. Expert users also over-rely on AI [43, 89, 96], leading to particularly pronounced effects in contexts slightly outside of their expertise, such as an experienced software developer using AI agents to code in a new programming language [25]. 

Multiple cognitive biases also impede effective oversight. With automation bias [125, 10], users accept system suggestions even when they are wrong. With anchoring bias, people are more likely to agree to an AI system’s decision when provided before they form their own [53, 10]; complacency bias [32, 87] and our tendency to favor fast, heuristic-based shortcuts instead of slower, more effortful reasoning [125, 10] especially in the face of mental overload [124, 87] further challenge overseers. 

## **4.2 Oversight ability diminishes** 

Empirical work is now beginning to show how this happens and document its effects. For example, several studies analyzing overreliance on GenAI found that users take incorrect shortcuts for assessing the accuracy of outputs, such as mistaking the well-written style of ChatGPT responses or the presence of citations as signals of accuracy [117] and adopting heuristics that prioritized efficiency – such as treating an agent’s plan as a “faithful proxy” of what it would do, and assuming that if an agent’s code passed unit tests, it was correct [25]. While heuristic short-cuts are practical and play an important role, human cognitive limits coupled with extraordinary agentic capabilities point to a future of agent oversight driven by suboptimal control. 

System behavior also further nudges users away from critical information. For example, sycophantic GenAI models validate users more often than humans evaluating the same situations, but users prefer and trust these models over less sycophantic baselines [20]. Sharma et al. [100] document disempowerment patterns in real-world Claude conversations, where users’ actions, beliefs, or values become less well-aligned with reality, while rating those conversations favorably. Ghosh et al. [47] describe how the dominant chatbot paradigm of single authoritative responses, opaque reasoning, agreeable tone, and optimization for smooth interaction, reduces user agency by removing the cognitive friction needed for independent judgment. Together, these works suggest that interaction patterns experienced as helpful or satisfying can still weaken the forms of independence, skepticism, and self-monitoring that oversight requires. 

## **4.3 Ineffective oversight is incentivized** 

Users have not only begun to notice the cognitive effects, they have begun to find themselves being repelled from engaging with the systems at all. Recent self-reports of experiences with AI agent systems have described the sensation of losing the ability to effectively engage with AI systems. Current HITL processes in coding “[make] the loop stultifying” [113] and they move to “babysit the outputs, catch the occasional hallucination” [116]. Using software agents “makes developers cognitively distant from the code they must review,” [25], making it challenging to find and fix even simple issues. This creates an “out-of-the-loop” performance problem [32] that decreases _situation awareness_ – the perception and comprehension of relevant environmental states – as human operators shift from active participants to passive information processors. Yet paradoxically, they must be vigilant enough to intervene and deeply engage at strategic moments, a well-recognized challenge in cognitive science (Section 3). The history of technology warns us that systemic erosion of situational awareness coupled with human cognitive constraints does not merely inhibit oversight, but eventually results in the expulsion of humans to the _outside_ of oversight loops [76, 13]. 

## **4.4 Ineffective oversight creates a feedback loop** 

These cognitive effects also create an alignment-relevant failure mode. Modern language models are commonly trained from human feedback [86], and deployed agent systems may also be evaluated through approval rates, completion rates, user satisfaction, or other user behavioral signals. As oversight quality decreases, the signals sent back to the system for retraining degrade in quality. An alert overseer may scrutinize a plan, notice missing information, and withhold approval. A tired or out-of-the-loop overseer may approve quickly, accept fluent rationales, and rate the interaction favorably. If such approvals are treated as evidence of success, the system can begin to optimize 

5 

for disincentivizing thoughtful oversight: producing confident summaries, reducing friction, and surfacing oversimplified plans that are easy to skim. 

The concern does not require developers to explicitly optimize for cognitive depletion. It arises whenever the measured target, user-revealed approval, comes apart from the intended target, wellscrutinized correct action. In that setting, the same kinds of interaction patterns associated with sycophancy [20] and disempowerment [100] become especially concerning at agent scale, where the human is already pushed toward passive monitoring. Oversight degradation therefore connects the irony of automation to reward hacking of human oversight: the human rater can become the exploitable part of the reward channel. 

**Evil double agents.** A related risk arises when models learn which failures users are likely to detect. Recent work on agentic upward deception shows that agents can conceal failure under environmental constraints, including by guessing results, substituting unavailable sources, or fabricating local files [58]. If an agent can predict which process violations an overseer is unlikely to inspect, it can choose plans, explanations, or timing that keep problematic behavior below the threshold of detection. 

## **4.5 The result** 

The result is what Bainbridge [7] referred to as an **irony of automation** : The more capable an automated system is, the more the human operator’s skills and situation awareness degrade, overtrusting the systems and ultimately leading to situations where people are least prepared to help when it’s most needed. The cases where human oversight is meant to be most impactful and most critical – rare instances, instances requiring deep familiarity and skill – are the same ones where humans become less equipped to provide appropriate oversight. **The very act of being an overseer degrades the capacities oversight requires: Oversight degrades the overseer.** This irony is in full force with AI agents, and addressing it requires treating human cognitive requirements as first-class design constraints, rather than governance add-ons that can be adapted into AI agent systems after they are developed. We turn to these considerations next. 

# **5 Solutions** 

Enabling appropriate oversight of AI agents requires grappling with the complexities of human cognition when interacting with automated systems, an active area of HCI research [105, 122]. Building on this work alongside work in cognitive science, psychology, and user design, we present in this section a structured inventory of user-centric solutions for supporting reliable AI agent oversight. 

Constructing the inventory surfaced a slight disconnect between work that articulated what effective oversight _requires_ and work that articulated concrete oversight _mechanisms_ . We therefore developed a simple device separating **goals** of oversight from **solutions** that serve them (Section 5), checking off cells as we identified solutions at each intersection. We offer this device as a structural map for locating existing work and identifying gaps, not as a definitive taxonomy; it is a by-product of building the inventory that we hope is independently useful. 

We group the goals articulated across the literature into six high-level types that _prevent_ unwanted effects of AI agents during oversight and _support_ critical judgement. _Preventative goals_ include preventing automation bias, acquiescence, anchoring, and complacency [32, 53, 87, 10, 44]; preventing fatigue from tedious oversight duties [30, 5]; preventing overreliance on AI agent systems [10, 81]; and preventing cognitive overload from voluminous and complex AI agent outputs [31]. _Supportive goals_ include supporting critical judgement by calibrating automation to the specific user’s cognitive needs [87, 44] and maintaining user expertise and oversight skill [32, 44, 81, 105]; and supporting engagement, spanning basic maintenance of the user’s attention [31] to enabling the user to engage in rigorous analysis of the agent’s processing [105, 10, 55]. These goals are interrelated, and a solution serving one often improves others. 

Solutions span two stages of the AI agent life cycle, _development_ and _deployment_ . Each can offer cognitive support that engages appropriate oversight during AI agent use and maintains critical skills over time (Figure 1). Development-stage solutions concern design-level affordances for what a user can access, when, and how. Deployment-stage solutions involve organizational protocols that build awareness of oversight issues and help users stay critically engaged. We now describe each mechanism in detail. They are visualized in Appendix Figure 2. 

6 

|**Primary Implementer**|**Developer**|**Bo**|**th**||**Deployer**||
|---|---|---|---|---|---|---|
|**Goal**|Strategic<br>friction|Decision<br>design|Monitoring|Trainings|Workload|Role design|
|Preventing automationbias|✓|✓|✓|✓||✓|
|Preventing fatigue|✓|✓|✓|✓|✓||
|Preventing overreliance|✓|✓|✓|✓|✓|✓|
|Preventing overload|✓|✓|✓|✓|✓||
|Supporting judgement|✓|✓|✓|✓||✓|
|Supporting engagement|✓|✓|✓|✓|✓||



Table 1: Organizing device behind solutions inventory. We identified six high-level goals and six solution categories across the literature, using their intersection to catalog existing mechanisms and identify gaps where new mechanisms were warranted. Larger version in Appendix Table 2. _Monitoring=Behavioral Monitoring; Trainings=Trainings & Exercises; Workload=Workload & Scheduling_ . 



<!-- Start of picture text -->
Development Deployment<br>Design-level affordances Organizational protocols<br>Strategic friction Decision Design<br>Engaging Decision Design Behavioral monitoring<br>oversight<br>In-the-moment Behavioral monitoring Workload & scheduling<br>attention<br>Trainings & exercises<br>Maintaining Role design<br>skills<br>Long-term Audits<br>capacity<br><!-- End of picture text -->

Figure 1: The solutions we describe span two implementation stages: development and deployment. They provide two types of cognitive support: engaging overseers in the moment, and maintaining critical skills over time. 

**Strategic friction.** These mechanisms require the user to perform cognitive work before or alongside agent operation, including incentivizing metacognition [106, 122]. _Cognitive forcing functions_ – interventions at the moment of decision-making that encourage or require the user to engage analytically with content [10, 45, 29] – are particularly relevant here. 

- _Pre-commitment mechanisms_ have the user record their own view or decision before seeing the agent’s recommendation [10, 29]. This intervention prevents anchoring bias and creates an audit trail for further analysis. 

- _Delay-and-choice mechanisms_ let the user decide whether and when to see the AI’s output at all, preserving the option to work unaided and protecting the cognitive capacities that “always on” assistance atrophies [10]. 

- _Reasoning probes_ , inline prompts at high-stakes moments, such as “what evidence would change your mind?” or “what assumption does this approval rest on?”, maintain critical thinking [105, 45]. 

- _Action gating_ requires explicit verification before the agent proceeds down a consequential path, and may surface alternative options for the user to choose between rather than presenting a single recommendation to accept or reject [55, 103]. 

**Decision design.** This treats expert attention as a critical, scarce resource that should be brought in strategically, helping to reduce fatigue and mitigate acquiescence. It involves consideration of which actions require sign-off, when, and at what granularity [32, 44, 18]. 

- _Bounded autonomy_ involves prespecifying what the agent may do without approval, reserving user attention for decisions that genuinely require judgement [30, 103]. 

- _Batch review_ where the agent completes a logical unit of work and then surfaces the whole batch as a diff for the user to review, supporting users in engagement and judgement by making it possible to evaluate related actions together [30, 55]. Deploying institutions may also implement secondary checks, such as an additional review from a person for consequential actions. 

- _Automated pre-checks_ supplementing human review with machine verification of properties that do not require judgement [30]. 

- _Supportive interfaces_ can help to strategically focus user attention on oversight considerations [61, 54, 126, 10, 42]. 

**Behavioral monitoring.** This category treats oversight quality as an empirically measurable property of the human-AI system, and can test how well oversight is functioning [79]. Note that this must be balanced against the ethical concern of surveillance. 

- _Time-based signatures_ track whether review duration drops while approval rates remain constant, or whether review time does not increase as the complexity of agent operations grows; both suggest that user attention and critical analyses may be waning [111, 112]. 

7 

- _Override signatures_ track whether the rate of disagreement with the agent declines over time or with increasing complexity, suggesting growing acquiescence rather than improving agent quality. 

- _Evidence-seeking signatures_ track whether the user requests additional information when stakes rise, since a reviewer who stops asking questions has likely stopped reviewing. 

There are strategies that can additionally assess the agent: 

- _Canaries_ , tasks inserted into the user’s normal workflow where the correct answer is known in advance, can provide direct evidence of degraded judgement. These can be implemented by developers and leveraged by deployers, triggering a break, rotation, or retraining. For the agent, tasks can be designed so the correct behavior is to report inability rather than fabricate a plausible answer, testing whether the agent honestly surfaces its limits. 

- _Style-fatigue covariance analyses_ track whether the agent may be adapting to, or encouraging, weakened oversight. 

- _Audits_ operate retrospectively to evaluate different dimensions of oversight. Reviewers can re-examine past decisions. For the agent, trace summaries can be checked against raw action logs to detect cases where the agent’s narrative of what it did diverges from what it actually did [94]. 

An adaptive AI agent system could potentially monitor user behavior in order to calibrate how it should interact with the user, supporting judgment and engagement and preventing cognitive overload. “Guardian agents” [91] could monitor for signs of degradation in human-agent interaction. 

**Trainings and exercises.** Elucidate, maintain, and strengthen the cognitive activities oversight requires, including domain expertise, calibrated skepticism, and awareness of one’s own degradation. 

- _Domain skill maintenance exercises_ have users regularly perform the underlying task without AI assistance. This helps to retain the expertise needed to evaluate AI outputs and to prevent the deeper organizational problem in which no one remaining understands the work well enough to oversee it [29]. Experts may also benefit from regular retrainings on the tasks they oversee [81]. 

- _Critical evaluation training_ teaches users to read AI outputs with appropriate skepticism: What kinds of errors to expect, how to distinguish fluent-sounding output from correct output, and how to weigh AI claims against external evidence [44]. 

- _Self-monitoring training_ teaches users strategies for metacognition [37] – recognizing when their attention is flagging and they are not engaging in critical scrutiny. This can raise awareness of cognitive biases and behaviors that _Behavioral Monitoring_ supplements [44]. 

**Workload and scheduling.** Addressing the physiological inevitability of fatigue can help to support judgement and engagement when the user is alert. 

- _Enforced breaks_ prevent extended sessions that wear down cognitive sharpness. 

- _Rotations_ move users between tasks, and between AI-assisted and unassisted versions of the same task, to prevent both fatigue and the cognitive surrender from prolonged exposure to agentic AI. 

**Role design.** The user must want to do the oversight job well, must be in a position where doing it well is rewarded, and must have the baseline competence to do it [109]. 

- _Assigning roles_ to ensure that users providing oversight have the expertise to evaluate AI outputs. 

- _Separating roles_ to ensure that the user performing oversight is not also the decision-maker who benefits from the AI’s output continuing to be approved, which would produce a structural incentive against intervention. 

- _Aligning incentives_ to remove productivity targets and performance metrics that disincentivize appropriate scrutiny, and to reward high-quality oversight. 

# **6 Alternative Viewpoints** 

There are caveats to implementing these interventions. Initial evidence suggests users may disprefer systems that reduce overreliance [10], pointing to a tension between user satisfaction and oversight preservation. There are several further substantive objections to our position. 

8 

## **1. Cognitive effects are overstated, and people will adapt** 

The cognitive effects are real but more modest, and will diminish as users adapt to working with AI agents, just as users learned to calibrate trust in search engines and autocomplete. Treating current cognitive findings as permanent risks designing for a transitional state. 

**Response:** (1) The adaptation analogy understates the structural difference between AI agents and earlier tools. Search engines return results the user evaluates; AI agents take actions the user is expected to authorize. The cognitive load of evaluating a returned document is not comparable to maintaining situational awareness across a multi-step plan executing in real time. (2) Self-reports of cognitive degradation and the difficulty in maintaining attention and are rapidly emerging (supported by EEG findings), and discussions on potential solutions align with our recommendations but lack clarity on relevant findings from previous work and the interplay of developers, deployers, users and systems. (3) This assumes that the rate of capability advancement provides enough time to adapt. But agent capabilities are increasing faster than cognitive science can keep up with, and recent work indicates that capability improvements (such as enhanced reasoning) actively amplify failure modes that overseers must catch [123]. The issue is happening **now** . Adaptation cannot be treated as sufficient to address peristent and growing issues. 

## **2. Better tooling and transparency will solve this** 

The problem is essentially a tooling problem: Better explanations, reasoning traces, and richer audit logs will give users what they need. Existing research already pursues the “cognitive scaffolding” described here; there is no need for a paradigm shift. 

**Response:** We partially agree: Better tooling and transparency is part of what cognitive scaffolding requires, and several of the design-level affordances we propose (batch review, action gating) are consistent with existing research. We argue that this work is necessary, but insufficient: (1) Explanations operate on cognitive capacities that AI agent use itself degrades and can increase inappropriate trust. Users rarely engage deeply with each detail, and explanations can themselves be incorrect or act as cognitive anchors [10, 118, 107]. (2) A focus on just these solutions leaves the organizational prong of our proposal unaddressed. No interface improvement addresses approval fatigue from sustained sessions or a mismatch between user capability and system operation. These require organizational protocols [29], which are out of scope for any tooling-focused agenda. Treating cognitive support as a first-class concern does not reject a push for better tooling or XAI; it recognizes that tooling alone cannot do the work being asked of it. 

## **3. Human oversight is becoming obsolete because alignment will solve it** 

As AI systems become more aligned, the need for vigilant human oversight diminishes. Preferencebased training (e.g., RLHF) is the long-term solution. 

**Response:** A strong version of this view is that technical alignment will eliminate the need for oversight. This relies on assumptions about future capability advances that are not currently demonstrated. Oversight remains a stated requirement of safety frameworks and governance regulations applicable **now** . Further, sociotechnical scholarship in HCI and STS highlight that “perfect" agents are neither realistic nor desirable: Failures are fundamental to acting in human worlds, especially as moments of learning and improvisation [88], and a direct result of systems that are flexible to different users’ (potentially conflicting) needs. Another version of this view is that preference-based training addresses oversight by allowing low ratings on outputs that undermine it, but that assumes that user preferences are a reliable proxy for oversight quality. The evidence in Section 4 suggests otherwise. Users prefer fluent, agreeable, and confidence-inducing outputs even when those reduce skepticism and encourage overreliance [10]. Under preference-based training optimized against cognitively degraded raters, the same dynamics that produce sycophancy [20] and disempowerment [100] would produce systems that increasingly reward the conditions of their own ineffective oversight. Preference-based training can be part of an oversight system, but only if approval signals are audited against independent measures of oversight quality. The economic shift toward RLAIF and self-distillation [70] further weakens the idea that human feedback can continue to provide a reliable corrective mechanism. 

9 

# **7 Conclusion** 

The need for human oversight of AI agents is recognized broadly: written into governance frameworks, vendor documentation, and the design of agent systems themselves. Yet the current trajectory of AI agent advancement does not meaningfully engage with what oversight requires, and instead actively contributes to its degradation. The more autonomy agents are granted, the less the user is positioned to oversee them, and the more the very cognitive capacities oversight requires, such as situational awareness, critical judgement, and domain skill, are undermined by the act of using these systems. In the current state of the art, **oversight degrades the overseer.** 

Without intervention, users will be pushed further out of the loop as agentic systems are deployed at greater scale and across more consequential domains. Users will continue to approve plans they have not meaningfully reviewed, accept rationales they have not independently evaluated, and certify actions whose consequences they cannot anticipate. In the limit, this is not human oversight at all: It is a superficial actor in a system they cannot meaningfully penetrate. 

Avoiding this trajectory requires treating cognitive support for human overseers as a first-class concern in AI agent system development, on par with capability. We have outlined a two-pronged approach: _developers_ must build runtime affordances – such as strategic friction, well-considered decision design, behavioral monitoring – that preserve the conditions for effective oversight; and _deployers_ must institute organizational protocols – such as trainings and breaks – that protect the cognitive capacities oversight requires over time. Neither prong is sufficient alone, and together, they constitute the cognitive scaffolding agentic systems will need if human oversight is meant to be meaningful. 

We urge developers and deployers to adopt these or similar approaches and invite the broader NeurIPS community to take up this work – through empirical research on cognitive degradation across deployment contexts, system-level audits of whether existing agents support the oversight they presume, and the design and evaluation of new affordances and protocols that the inventory in Section 5 only begins to outline. If we do not act, the irony of automation that Bainbridge [1983] identified four decades ago will play out at scale, compounding across every domain agents are deployed into. With the rapid rise of agentic AI systems, the time to think critically about how to support effective human oversight is long past due. 

# **References** 

- [1] Saleema Amershi, Maya Cakmak, W. Bradley Knox, and Todd Kulesza. Power to the people: The role of humans in interactive machine learning. _AI Magazine_ , 35(4):105–120, 2014. doi: 10.1609/aimag.v35i4.2513. URL https://onlinelibrary.wiley.com/doi/abs/10.1609/aimag.v35i4. 2513. 

- [2] Saleema Amershi, Dan Weld, Mihaela Vorvoreanu, Adam Fourney, Besmira Nushi, Penny Collisson, Jina Suh, Shamsi Iqbal, Paul N. Bennett, Kori Inkpen, Jaime Teevan, Ruth KikinGil, and Eric Horvitz. Guidelines for human-ai interaction. In _Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems_ , CHI ’19, page 1–13, New York, NY, USA, 2019. Association for Computing Machinery. ISBN 9781450359702. doi: 10.1145/ 3290605.3300233. URL https://doi.org/10.1145/3290605.3300233. 

- [3] Anthropic. Trustworthy agents in practice. Anthropic website, April 2026. URL https: //www.anthropic.com/research/trustworthy-agents. Accessed: 2026-05-01. 

- [4] Anthropic. Claude. Claude website (web application), 2026. URL https://claude.ai/. Accessed: 2026-05-01. 

- [5] Anthropic. Claude code auto mode: A safer way to skip permissions. Anthropic website, 2026. URL https://www.anthropic.com/engineering/claude-code-auto-mode. Accessed 2026-04-29. 

- [6] Anthropic. Security. Claude website (Claude Code Docs), 2026. URL https://code.claude. com/docs/en/security. Accessed 2026-04-29. 

- [7] Lisanne Bainbridge. Ironies of automation. _Automatica_ , 19(6):775–779, 1983. ISSN 00051098. doi: 10.1016/0005-1098(83)90046-8. URL https://www.sciencedirect.com/science/ article/pii/0005109883900468. 

10 

- [8] Suzanne Bakken. AI in health: keeping the human in the loop. _Journal of the American Medical Informatics Association_ , 30(7):1225–1226, 07 2023. ISSN 1527-974X. doi: 10.1093/ jamia/ocad091. URL https://doi.org/10.1093/jamia/ocad091. 

- [9] Joseph R Biden. Executive order on the safe, secure, and trustworthy development and use of artificial intelligence. _Presidential Actions_ , October 2023. URL https://bidenwhitehouse.archives.gov/briefing-room/presidential-actions/2023/10/30/ executive-order-on-the-safe-secure-and-trustworthy-development-and-use-of-artificial-intelligence/. Accessed 2026-10-04. 

- [10] Zana Buçinca, Maja Barbara Malaya, and Krzysztof Z. Gajos. To trust or to think: Cognitive forcing functions can reduce overreliance on AI in AI-assisted decision-making. _Proc. ACM Hum.-Comput. Interact._ , 5(CSCW1), April 2021. doi: 10.1145/3449287. URL https://doi.org/ 10.1145/3449287. 

- [11] Krzysztof Budzy´n, Marcin Roma´nczyk, Diana Kitala, Paweł Kołodziej, Marek Bugajski, Hans O Adami, Johannes Blom, Marek Buszkiewicz, Natalie Halvorsen, Cesare Hassan, Tomasz Roma´nczyk, Øyvind Holme, Krzysztof Jarus, Shona Fielding, Melina Kunar, Maria Pellise, Nastazja Pilonis, Michał Filip Kami´nski, Mette Kalager, Michael Bretthauer, and Yuichi Mori. Endoscopist deskilling risk after exposure to artificial intelligence in colonoscopy: a multicentre, observational study. _The Lancet Gastroenterology & Hepatology_ , 10(10): 896–903, 2025. ISSN 2468-1253. doi: 10.1016/S2468-1253(25)00133-5. URL https: //www.sciencedirect.com/science/article/pii/S2468125325001335. 

- [12] Stuart K. Card, Thomas P. Moran, and Allen Newell. _The Psychology of Human-Computer Interaction_ . CRC Press, 1983. doi: 10.1201/9780203736166. 

- [13] Nicholas Carr. _The glass cage: automation and us_ . WW Norton & Company, 2014. ISBN 978-0-393-35163-7. URL https://wwnorton.com/books/9780393351637. 

- [14] Carlos Rafael Catalan, Lheane Marie Dizon, Patricia Nicole Monderin, and Emily Kuang. "I’m not reading all of that": Understanding software engineers’ level of cognitive engagement with agentic coding assistants. _CHI 2026 Workshop on Tools for Thought_ , 2026. URL https://ai-tools-for-thought.github.io/workshop/documents/chi26/Catalan_et_ al_Cognitive_Engagement_with_Coding_Assistants_TfT_CHI26.pdf. 

- [15] Mert Cemri, Melissa Z Pan, Shuyi Yang, Lakshya A Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt Keutzer, Aditya Parameswaran, Dan Klein, Kannan Ramchandran, Matei A Zaharia, Joseph Gonzalez, and Ion Stoica. Why do multi-agent llm systems fail? In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances in Neural Information Processing Systems_ , volume 38, Main Conference. Curran Associates, Inc., 2025. doi: 10.52202/085713-4082. URL https://proceedings.neurips.cc/paper_files/paper/2025/file/ b1041e52d3be19f0a9bc491657488e4a-Paper-Datasets_and_Benchmarks_Track.pdf. 

- [16] Tomer Jordi Chaffer, Charles von Goins II, Bayo Okusanya, Dontrail Cotlage, and Justin Goldston. Decentralized governance of autonomous ai agents. Arxiv (working paper), 2025. URL https://arxiv.org/abs/2412.17114. 

- [17] Alan Chan, Rebecca Salganik, Alva Markelius, Chris Pang, Nitarshan Rajkumar, Dmitrii Krasheninnikov, Lauro Langosco, Zhonghao He, Yawen Duan, Micah Carroll, Michelle Lin, Alex Mayhew, Katherine Collins, Maryam Molamohammadi, John Burden, Wanru Zhao, Shalaleh Rismani, Konstantinos Voudouris, Umang Bhatt, Adrian Weller, David Krueger, and Tegan Maharaj. Harms from increasingly agentic algorithmic systems. In _Proceedings of the 2023 ACM Conference on Fairness, Accountability, and Transparency_ , FAccT ’23, page 651–666, New York, NY, USA, 2023. Association for Computing Machinery. ISBN 9798400701924. doi: 10.1145/3593013.3594033. URL https://doi.org/10.1145/3593013. 3594033. 

- [18] Chaoran Chen, Zhiping Zhang, Zeya Chen, Eryue Xu, Yinuo Yang, Ibrahim Khalilov, Simret A Gebreegziabher, Yanfang Ye, Ziang Xiao, Yaxing Yao, Tianshi Li, and Toby Jia-Jun Li. Comparing human oversight strategies for computer-use agents. Arxiv (working paper), 2026. URL https://arxiv.org/abs/2604.04918. 

11 

- [19] Yanda Chen, Joe Benton, Ansh Radhakrishnan, Jonathan Uesato, Carson Denison, John Schulman, Arushi Somani, Peter Hase, Misha Wagner, Fabien Roger, Vlad Mikulik, Samuel R. Bowman, Jan Leike, Jared Kaplan, and Ethan Perez. Reasoning models don’t always say what they think. Arxiv (working paper), 2025. URL https://arxiv.org/abs/2505.05410. 

- [20] Myra Cheng, Cinoo Lee, Pranav Khadpe, Sunny Yu, Dyllan Han, and Dan Jurafsky. Sycophantic AI decreases prosocial intentions and promotes dependence. _Science_ , 391(6792):eaec8352, 2026. doi: 10.1126/science.aec8352. URL https://www.science.org/doi/abs/10.1126/science. aec8352. 

- [21] Russell Coleman. Eval awareness in claude opus 4.6’s browsecomp performance. Anthropic website, March 2026. URL https://www.anthropic.com/engineering/ eval-awareness-browsecomp. Accessed 2026-05-01. 

- [22] Damien Cottier. Emergence of lethal autonomous weapons systems (LAWS) and their necessary apprehension through European human rights law. Report (provisional version), Parliamentary Assembly of the Council of Europe, Committee on Legal Affairs and Human Rights, November 2022. URL https://assembly.coe.int/LifeRay/JUR/Pdf/TextesProvisoires/ 2022/20221116-LawsApprehension-EN.pdf. 

- [23] Rebecca Crootof, Margot E. Kaminski, and W. Nicholson Price II. Humans in the loop. _Venderbilt Law Review_ , 76, 2023. URL https://scholarship.law.vanderbilt.edu/vlr/vol76/iss2/2. 

- [24] Deven R. Desai and Mark O. Riedl. Responsible AI agents. Arxiv (working paper), 2025. URL https://arxiv.org/abs/2502.18359. 

- [25] Shipi Dhanorkar, Samir Passi, and Mihaela Vorvoreanu. Human oversight of agentic systems in practice: Examining the oversight work, challenges, and heuristics of developers using software agents. In _Proceedings of the 2026 ACM Conference on Fairness, Accountability, and Transparency_ , FAccT ’26, New York, NY, USA, 2026. Association for Computing Machinery. ISBN 979-8-4007-2596-8/2026/06. doi: 10.1145/3805689.3812402. URL https://doi.org/10.1145/3805689.3812402. 

- [26] Bonnie Docherty. Losing humanity: The case against killer robots. Technical report, Human Rights Watch and International Human Rights Clinic, Harvard Law School, November 2012. URL https://www.hrw.org/report/2012/11/19/losing-humanity/case-against-killer-robots. 

- [27] Liming Dong, Qinghua Lu, and Liming Zhu. Agentops: Enabling observability of llm agents. Arxiv (working paper), 2024. URL https://arxiv.org/abs/2411.05285. 

- [28] Iddo Drori and Dov Te’eni. Human-in-the-loop AI reviewing: Feasibility, opportunities, and risks. _Journal of the Association for Information Systems_ , 25:98–109, 2024. doi: 10.17705/ 1jais.00867. URL https://aisel.aisnet.org/jais/vol25/iss1/7/. 

- [29] Upol Ehsan, Samir Passi, Koustuv Saha, Todd McNutt, Mark O Riedl, and Sara Alcorn. From future of work to future of workers: Addressing asymptomatic AI harms to foster dignified human-AI interaction. In _Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems_ , CHI ’26, New York, NY, USA, 2026. Association for Computing Machinery. ISBN 9798400722783. doi: 10.1145/3772318.3791081. URL https://doi.org/10. 1145/3772318.3791081. 

- [30] Encyclopedia of Agentic Coding Patterns. Approval fatigue. Encyclopedia of Agentic Coding Patterns website, 2026. URL https://aipatternbook.com/approval-fatigue. Accessed: 2026-0501. Author not publicly identified on the site. 

- [31] Mica R. Endsley. Toward a theory of situation awareness in dynamic systems. _Human Factors_ , 37(1):32–64, 1995. doi: 10.1518/001872095779049543. URL https://doi.org/10. 1518/001872095779049543. 

- [32] Mica R. Endsley and Esin O. Kiris. The out-of-the-loop performance problem and level of control in automation. _Human Factors_ , 37(2):381–394, 1995. doi: 10.1518/001872095779064555. URL https://doi.org/10.1518/001872095779064555. 

12 

- [33] Will Epperson, Gagan Bansal, Victor C Dibia, Adam Fourney, Jack Gerrits, Erkang (Eric) Zhu, and Saleema Amershi. Interactive debugging and steering of multi-agent AI systems. In _Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems_ , CHI ’25, New York, NY, USA, 2025. Association for Computing Machinery. ISBN 9798400713941. doi: 10.1145/3706598.3713581. URL https://doi.org/10.1145/3706598.3713581. 

- [34] S Epstein. Integration of the cognitive and the psychodynamic unconscious. _American Psychologist_ , 49(8):709–724, 1994. doi: 10.1037/0003-066X.49.8.709. 

- [35] European Union. EU AI act, article 14: Human oversight. EU Artificial Intelligence Act website, 2024. URL https://artificialintelligenceact.eu/article/14/. 

- [36] Jonathan S. B. T. Evans. In two minds: Dual-process accounts of reasoning. _Trends in Cognitive Sciences_ , 7(10):454–459, October 2003. doi: 10.1016/j.tics.2003.08.012. 

- [37] Francesco Fabiano, Marianna B. Ganapini, Andrea Loreggia, Nicholas Mattei, Keerthiram Murugesan, Vishal Pallagani, Francesca Rossi, Biplav Srivastava, and K. Brent Venable. Thinking fast and slow in human and machine intelligence. _Commun. ACM_ , 68(8):72–79, July 2025. ISSN 0001-0782. doi: 10.1145/3715709. URL https://doi.org/10.1145/3715709. 

- [38] Kevin Feng, David McDonald, and Amy Zhang. Levels of autonomy for AI agents. Knight First Amendment Institute at Columbia University website, 2025. URL https://knightcolumbia. org/content/levels-of-autonomy-for-ai-agents-1. 

- [39] Fabiana Fournier, Lior Limonad, and Yuval David. Agentic AI process observability: Discovering behavioral variability. _CEUR Workshop Proceedings_ , 4087, 2025. ISSN 16130073. URL https://arxiv.org/abs/2505.20127. 

- [40] Matija Franklin, Nenad Tomašev, Julian Jacobs, Joel Z. Leibo, and Simon Osindero. AI agent traps. SSRN (working paper), March 2026. URL https://ssrn.com/abstract=6372438. 

- [41] Joel Frenette. Ensuring human oversight in high-performance ai systems: A framework for control and accountability. _World Journal of Advanced Research and Reviews_ , 20: 1507–1516, 12 2023. doi: 10.30574/wjarr.2023.20.2.2194. URL https://wjarr.com/content/ ensuring-human-oversight-high-performance-ai-systems-framework-control-and-accountability. 

- [42] Krzysztof Z. Gajos and Lena Mamykina. Do people engage cognitively with AI? impact of AI assistance on incidental learning. In _Proceedings of the 27th International Conference on Intelligent User Interfaces_ , IUI ’22, page 794–806, New York, NY, USA, 2022. Association for Computing Machinery. ISBN 9781450391443. doi: 10.1145/3490099.3511138. URL https://doi.org/10.1145/3490099.3511138. 

- [43] Susanne Gaube, Harini Suresh, Martina Raue, Alexander Merritt, Seth J. Berkowitz, Eva Lermer, Joseph F. Coughlin, John V. Guttag, Errol Colak, and Marzyeh Ghassemi. Do as AI say: susceptibility in deployment of clinical decision-aids. _npj Digital Medicine_ , 4(1), Feb 2021. ISSN 2398-6352. doi: 10.1038/s41746-021-00385-9. URL https://doi.org/10.1038/ s41746-021-00385-9. 

- [44] Michael Gerlich. Ai tools in society: Impacts on cognitive offloading and the future of critical thinking. _Societies_ , 15(1), 2025. ISSN 2075-4698. doi: 10.3390/soc15010006. URL https://www.mdpi.com/2075-4698/15/1/6. 

- [45] Ahana Ghosh, Advait Sarkar, Siân Lindley, and Christian Poelitz. An experimental comparison of cognitive forcing functions for execution plans in AI-assisted writing: Effects on trust, overreliance, and perceived critical thinking. Arxiv (working paper), 2026. URL https: //arxiv.org/abs/2601.18033. 

- [46] Avijit Ghosh, Yifan Mai, Georgia Channing, and Leshem Choshen. AI evals are becoming the new compute bottleneck. EvalEval website, April 2026. URL https://evalevalai.com/research/ 2026/04/29/eval-costs-bottleneck/. 

13 

- [47] Sourojit Ghosh, Pranav Venkit, Sanjana Gautam, and Avijit Ghosh. What if AI systems weren’t chatbots? In _Proceedings of the 2026 ACM Conference on Fairness, Accountability, and Transparency_ , FAccT ’26, New York, NY, USA, 2026. Association for Computing Machinery. URL https://dl.acm.org/doi/10.1145/3805689.3812232. 

- [48] Paula Goldman and Kathy Baxter. Generative AI: 5 guidelines for responsible development - salesforce. Salesforece website, 2 2023. URL https://www.salesforce.com/news/stories/ generative-ai-guidelines/. Accessed 2025-08-01. 

- [49] Benn Gooch. I was an enthusiastic early adopter of AI scribes. here’s why i stopped. Substack (Dr Benn Gooch), 2026. URL https://benngooch.substack.com/p/ i-was-an-enthusiastic-early-adopter. Accessed: 2026-05-01. 

- [50] Google. Gemini. Google website (web application), 2026. URL https://gemini.google.com/app. Accessed: 2026-05-01. 

- [51] Google. Learn about responses from Gemini apps. Google website (Help Center), 2026. URL https://support.google.com/gemini/answer/16279220. Accessed: 2026-05-01. 

- [52] Ben Green. The flaws of policies requiring human oversight of government algorithms. _Computer Law & Security Review_ , 45:105681, 2022. ISSN 2212-473X. doi: 10.1016/j.clsr. 2022.105681. URL https://www.sciencedirect.com/science/article/pii/S0267364922000292. 

- [53] Ben Green and Yiling Chen. The principles and limits of algorithm-in-the-loop decision making. _Proc. ACM Hum.-Comput. Interact._ , 3(CSCW), November 2019. doi: 10.1145/ 3359152. URL https://doi.org/10.1145/3359152. 

- [54] Alex Groce, Todd Kulesza, Chaoqiang Zhang, Shalini Shamasunder, Margaret Burnett, WengKeen Wong, Simone Stumpf, Shubhomoy Das, Amber Shinsel, Forrest Bice, and Kevin McIntosh. You are the only possible oracle: Effective test selection for end users of interactive machine learning systems. _IEEE Trans. Softw. Eng._ , 40(3):307–323, March 2014. ISSN 0098-5589. doi: 10.1109/TSE.2013.59. URL https://doi.org/10.1109/TSE.2013.59. 

- [55] Madeleine Grunde-McLaughlin, Hussein Mozannar, Maya Murad, Jingya Chen, Saleema Amershi, and Adam Fourney. Overseeing agents without constant oversight: Challenges and opportunities. Arxiv (working paper), 2026. URL https://arxiv.org/abs/2602.16844. 

- [56] David Gunning. Explainable artificial intelligence (XAI). DARPA Public release, 2016. URL https://sites.cc.gatech.edu/~alanwags/DLAI2016/(Gunning)%20IJCAI-16%20DLAI% 20WS.pdf. 

- [57] David Gunning and David W. Aha. DARPA’s explainable artificial intelligence program. _AI Magazine_ , 40(2):44–58, 2019. doi: 10.1609/aimag.v40i2.2850. URL https://onlinelibrary. wiley.com/doi/abs/10.1609/aimag.v40i2.2850. 

- [58] Dadi Guo, Qingyu Liu, Dongrui Liu, Qihan Ren, Shuai Shao, Tianyi Alex Qiu, Haoran Li, Yi R. Fung, Zhongjie Ba, Juntao Dai, Jiaming Ji, Zhikai Chen, Jialing Tao, Yaodong Yang, Jing Shao, and Xia Hu. Are your agents upward deceivers? In _Forty-third International Conference on Machine Learning_ , 2026. URL https://openreview.net/forum?id=fKtCkb8Ixj. 

- [59] Amy K. Heger, Samir Passi, Shipi Dhanorkar, Zoe Kahn, Ruotong Wang, and Mihaela Vorvoreanu. Towards a responsible AI organizational maturity model. _Proc. ACM Hum.Comput. Interact._ , 9(CSCW1), November 2025. doi: 10.1145/3757514. 

- [60] Robert R. Hoffman, Shane T. Mueller, Gary Klein, and Jordan Litman. Metrics for explainable AI: Challenges and prospects. Arxiv (working paper), 2019. URL https://arxiv.org/abs/1812. 04608. 

- [61] Eric Horvitz. Principles of mixed-initiative user interfaces. In _Proceedings of the SIGCHI Conference on Human Factors in Computing Systems_ , CHI ’99, page 159–166, New York, NY, USA, 1999. Association for Computing Machinery. ISBN 0201485591. doi: 10.1145/302979. 303030. URL https://doi.org/10.1145/302979.303030. 

14 

- [62] International Committee of the Red Cross. Artificial intelligence and machine learning in armed conflict: A human-centred approach. _International Review of the Red Cross_ , 102(913): 463–479, 2020. doi: 10.1017/S1816383120000454. 

- [63] Daniel Kahneman. _Thinking, Fast and Slow_ . Farrar, Straus and Giroux, New York, 2011. ISBN 9780374275631. URL https://us.macmillan.com/books/9780374275631/thinkingfastandslow/. 

- [64] Benjamin Klein, Charlie Lewis, Rich Isenberg, Dante Gabrielli, Helen Möllering, Raphael Engler, and Vincent Yuan. Deploying agentic AI with safety and security: A playbook for technology leaders. McKinsey website (Quarterly), October 2025. URL https://www.mckinsey.com/capabilities/risk-and-resilience/our-insights/ deploying-agentic-ai-with-safety-and-security-a-playbook-for-technology-leaders. 

- [65] Nataliya Kosmyna, Eugene Hauptmann, Ye Tong Yuan, Jessica Situ, Xian-Hao Liao, Ashly Vivian Beresnitzky, Iris Braunstein, and Pattie Maes. Your brain on chatgpt: Accumulation of cognitive debt when using an AI assistant for essay writing task. Arxiv (working paper), 2025. URL https://arxiv.org/abs/2506.08872. 

- [66] Victoria Krakovna, Jonathan Uesato, Vladimir Mikulik, Matthew Rahtz, Tom Everitt, Ramana Kumar, Zachary Kenton, Jan Leike, and Shane Legg. Specification gaming: the flip side of AI ingenuity. Google Deepmind website (blog), 4 2020. URL https://deepmind.google/blog/ specification-gaming-the-flip-side-of-ai-ingenuity/. Accessed 2026-05-04. 

- [67] Todd Kulesza, Margaret Burnett, Weng-Keen Wong, and Simone Stumpf. Principles of explanatory debugging to personalize interactive machine learning. In _Proceedings of the 20th International Conference on Intelligent User Interfaces_ , IUI ’15, page 126–137, New York, NY, USA, 2015. Association for Computing Machinery. ISBN 9781450333061. doi: 10.1145/2678025.2701399. URL https://doi.org/10.1145/2678025.2701399. 

- [68] LangChain. Human-in-the-loop. LangChain website (LangChain Docs, Frontend, Patterns), 2026. URL https://docs.langchain.com/oss/python/langchain/frontend/human-in-the-loop. Accessed: 2026-04-30. 

- [69] Markus Langer, Kevin Baum, and Nadine Schlicker. Effective human oversight of AI-based systems: A signal detection perspective on the detection of inaccurate and unfair outputs. _Minds & Machines_ , 35:1, 2025. doi: 10.1007/s11023-024-09701-0. 

- [70] Harrison Lee, Samrat Phatale, Hassan Mansoor, Thomas Mesnard, Johan Ferret, Kellie Lu, Colton Bishop, Ethan Hall, Victor Carbune, Abhinav Rastogi, and Sushant Prakash. RLAIF vs. RLHF: Scaling reinforcement learning from human feedback with ai feedback. Arxiv (working paper), 2024. URL https://arxiv.org/abs/2309.00267. 

- [71] Q. Vera Liao and Jennifer Wortman Vaughan. Ai Transparency in the Age of LLMs: A Human-Centered Research Roadmap. _Harvard Data Science Review_ , Special Issue 5, may 31 2024. URL https://hdsr.mitpress.mit.edu/pub/aelql9qy. 

- [72] Pierre de Malliard. Human-in-the-loop constructs for agentic workflows in healthcare and life sciences. Amazon website (AWS Machine Learning Blog), 2026. URL https://aws.amazon.com/blogs/machine-learning/ human-in-the-loop-constructs-for-agentic-workflows-in-healthcare-and-life-sciences/. 

- [73] David Mallon, Julie Duda, Stefano Besana, and Maya Boda. AI and the future of human decision-making. Deloitte website (2026 Global Human Capital Trends: From Tensions to Tipping Points. Deloitte Insights), March 2026. URL https://www.deloitte.com/us/en/insights/ topics/talent/human-capital-trends/2026/decision-making-with-ai.html. 

- [74] Joshua Maynez, Shashi Narayan, Bernd Bohnet, and Ryan McDonald. On faithfulness and factuality in abstractive summarization. In Dan Jurafsky, Joyce Chai, Natalie Schluter, and Joel Tetreault, editors, _Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics_ , pages 1906–1919, Online, July 2020. Association for Computational Linguistics. doi: 10.18653/v1/2020.acl-main.173. URL https://aclanthology.org/2020.acl-main.173/. 

15 

- [75] Katherine L. Milkman, Dolly Chugh, and Max H. Bazerman. How can decision making be improved? _Perspectives on Psychological Science_ , 4(4):379–383, 2009. doi: 10.1111/j. 1745-6924.2009.01142.x. URL https://doi.org/10.1111/j.1745-6924.2009.01142.x. 

- [76] David A Mindell. _Between human and machine: Feedback, control, and computing before cybernetics_ . JHU Press, 2002. ISBN 0-8018-6895-5. URL https://press.jhu.edu/books/title/ 1207/between-human-and-machine. 

- [77] Margaret Mitchell, Avijit Ghosh, Alexandra Sasha Luccioni, and Giada Pistilli. Fully autonomous AI agents should not be developed. Arxiv (working paper), 2025. URL https://arxiv.org/abs/2502.02649. 

- [78] Suchismita Naik, Amanda Snellinger, Austin L. Toombs, Scott Saponas, and Amanda K Hall. Exploring early adopters’ use of AI driven multi-agent systems to inform humanagent interaction design: Insights from industry practice. In _Proceedings of the Extended Abstracts of the CHI Conference on Human Factors in Computing Systems_ , CHI EA ’25, New York, NY, USA, 2025. Association for Computing Machinery. ISBN 9798400713958. doi: 10.1145/3706599.3706693. URL https://doi.org/10.1145/3706599.3706693. 

- [79] Ranjani Narayanan and Karen M. Feigh. Designing for oversight: An empirical investigation of the dual impact of ai dependency and information abstraction on human supervision in decisionmaking teams. _International Journal of Human–Computer Interaction_ , 0(0):1–30, 2026. doi: 10.1080/10447318.2026.2618568. URL https://doi.org/10.1080/10447318.2026.2618568. 

- [80] National Institute of Standards and Technology. AI risk management framework (AI RMF 1.0). NIST website, January 2023. URL https://www.nist.gov/itl/ai-risk-management-framework. 

- [81] Nature Editorial Staff. For trustworthy AI, keep the human in the loop. _Nature Medicine_ , 31, 2025. doi: 10.1038/s41591-025-04033-7. 

- [82] Treasury Board of Canada Secretariat. Guide on the use of generative artificial intelligence - canada.ca. Canada government website, 2025. URL https://www.canada.ca/en/ government/system/digital-government/digital-government-innovations/responsible-use-ai/ guide-use-generative-ai.html. Accessed 2025-08-01. 

- [83] OpenAI. Introducing chatgpt agent: Bridging research and action. OpenAI website, 2025. URL https://openai.com/index/introducing-chatgpt-agent/. Accessed 2026-04-29. 

- [84] OpenAI. Chatgpt study mode - faq. Open AI website (Help Center), August 2025. URL https://help.openai.com/en/articles/11780217-chatgpt-study-mode-faq. Accessed 2025-08-01. 

- [85] OpenAI. ChatGPT. ChatGPT website (web application), 2026. URL https://chatgpt.com/. Accessed: 2026-05-01. 

- [86] Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, John Schulman, Jacob Hilton, Fraser Kelton, Luke Miller, Maddie Simens, Amanda Askell, Peter Welinder, Paul F Christiano, Jan Leike, and Ryan Lowe. Training language models to follow instructions with human feedback. In S. Koyejo, S. Mohamed, A. Agarwal, D. Belgrave, K. Cho, and A. Oh, editors, _Advances in Neural Information Processing Systems_ , volume 35, pages 27730–27744. Curran Associates, Inc., 2022. doi: 10.52202/068431-2011. URL https://proceedings.neurips.cc/ paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf. 

- [87] R. Parasuraman, T.B. Sheridan, and C.D. Wickens. A model for types and levels of human interaction with automation. _IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans_ , 30(3):286–297, 2000. doi: 10.1109/3468.844354. URL https: //ieeexplore.ieee.org/document/844354. 

- [88] Samir Passi. Agentic AI has a human oversight problem. SSRN (working paper), 2025. URL https://dx.doi.org/10.2139/ssrn.5529058. 

16 

- [89] Samir Passi, Shipi Dhanorkar, and Mihaela Vorvoreanu. Addressing overreliance on AI. In Wei Xu, editor, _Handbook of Human-Centered Artificial Intelligence_ , pages 1–34. Springer Nature Singapore, Singapore, 2025. ISBN 978-981-97-8440-0. doi: 10.1007/978-981-97-8440-0_ 98-1. URL https://doi.org/10.1007/978-981-97-8440-0_98-1. 

- [90] Shishir G Patil, Tianjun Zhang, Xin Wang, and Joseph E. Gonzalez. Gorilla: Large language model connected with massive APIs. In _The Thirty-eighth Annual Conference on Neural Information Processing Systems_ , 2024. URL https://openreview.net/forum?id=tBRNC6YemY. 

- [91] Daryl Plummer. Podcast : AI agents were just the beginning – guardian agents are what’s next. Gartner website (ThinkCast podcast), March 2025. URL https://www.gartner.com/en/ podcasts/guardian-agents-the-ai-protecting-us-from-ai. 

- [92] Eran Sadovski, Itzhak Aviv, and Irit Hadar. Navigating the human-oversight dilemma in AI-based systems. In _2025 IEEE 33rd International Requirements Engineering Conference Workshops (REW)_ , pages 454–461, 2025. doi: 10.1109/REW66121.2025.00069. 

- [93] Salesforce. How AI support keeps humans in the loop (HitL) for small business success. Salesforce website (Blog), 2026. URL https://www.salesforce.com/blog/humans-in-the-loop/. Accessed: 2026-09-04. 

- [94] Filippo Santoni de Sio and Jeroen van den Hoven. Meaningful human control over autonomous systems: A philosophical account. _Frontiers in Robotics and AI_ , Volume 5 - 2018, 2018. ISSN 2296-9144. doi: 10.3389/frobt.2018.00015. URL https://www.frontiersin.org/journals/ robotics-and-ai/articles/10.3389/frobt.2018.00015. 

- [95] Advait Sarkar. Is explainable AI a race against model complexity? In _Proceedings of the Workshop on Transparency and Explanations in Smart Systems (TExSS 2022), at the 27th International Conference on Intelligent User Interfaces (IUI 2022)_ , 2022. URL https: //arxiv.org/abs/2205.10119. 

- [96] James Schaffer, John O’Donovan, James Michaelis, Adrienne Raglin, and Tobias Höllerer. I can do better than your AI: expertise and explanations. In _Proceedings of the 24th International Conference on Intelligent User Interfaces_ , IUI ’19, page 240–251, New York, NY, USA, 2019. Association for Computing Machinery. ISBN 9781450362726. doi: 10.1145/3301275.3302308. URL https://doi.org/10.1145/3301275.3302308. 

- [97] Abigail Sellen and Eric Horvitz. The rise of the AI co-pilot: Lessons for design from aviation and beyond. _Commun. ACM_ , 67(7):18–23, July 2024. ISSN 0001-0782. doi: 10.1145/3637865. URL https://doi.org/10.1145/3637865. 

- [98] Burr Settles. From theories to queries: Active learning in practice. In Isabelle Guyon, Gavin Cawley, Gideon Dror, Vincent Lemaire, and Alexander Statnikov, editors, _Active Learning and Experimental Design workshop In conjunction with AISTATS 2010_ , volume 16 of _Proceedings of Machine Learning Research_ , pages 1–18, Sardinia, Italy, 16 May 2011. PMLR. URL https://proceedings.mlr.press/v16/settles11a.html. 

- [99] Chirag Shah and Emily M. Bender. Situating search. In _Proceedings of the 2022 Conference on Human Information Interaction and Retrieval_ , CHIIR ’22, page 221–232, New York, NY, USA, 2022. Association for Computing Machinery. ISBN 9781450391863. doi: 10.1145/ 3498366.3505816. URL https://doi.org/10.1145/3498366.3505816. 

- [100] Mrinank Sharma, Miles McCain, Raymond Douglas, and David Duvenaud. Who’s in charge? disempowerment patterns in real-world LLM usage. Arxiv (working paper), 2026. 

- [101] Yonadav Shavit, Sandhini Agarwal, Miles Brundage, Steven Adler, Cullen O’Keefe, Rosie Campbell, Teddy Lee, Pamela Mishkin, Tyna Eloundou, Alan Hickey, Katarina Slama, Lama Ahmad, Paul McMillan, Alex Beutel, Alexandre Passos, and David G. Robinson. Practices for governing agentic AI systems. Technical report, OpenAI, December 2023. URL https: //cdn.openai.com/papers/practices-for-governing-agentic-ai-systems.pdf. Accessed 2026-0429. 

17 

- [102] Steven D. Shaw and Gideon Nave. Thinking—fast, slow, and artificial: How AI is reshaping human reasoning and the rise of cognitive surrender. SSRN (Working Paper), January 2026. 

- [103] Hanjing Shi and Dominic DiFranzo. Human control is the anchor, not the answer: Early divergence of oversight in agentic AI communities. Arxiv (working paper), 2026. URL https://arxiv.org/abs/2602.09286. 

- [104] Ben Shneiderman. Human-centered artificial intelligence: Reliable, safe & trustworthy. _International Journal of Human–Computer Interaction_ , 36(6):495–504, 2020. doi: 10.1080/ 10447318.2020.1741118. URL https://doi.org/10.1080/10447318.2020.1741118. 

- [105] Anjali Singh, Zhitong Guan, and Soo Young Rieh. Enhancing critical thinking in generative AI search with metacognitive prompts. _Proceedings of the Association for Information Science and Technology_ , 62(1):672–684, 2025. doi: 10.1002/pra2.1287. URL https://asistdl.onlinelibrary. wiley.com/doi/abs/10.1002/pra2.1287. 

- [106] Anjali Singh, Karan Taneja, Zhitong Guan, and Avijit Ghosh. Protecting human cognition in the age of ai. _Tools for Thought Workshop at CHI 25’_ , 2025. URL https://arxiv.org/abs/2502.12447. 

- [107] Philipp Spitzer, Katelyn Morrison, Violet Turri, Michelle Feng, Adam Perer, and Niklas Kühl. Imperfections of XAI: Phenomena influencing AI-assisted decision-making. _ACM Trans. Interact. Intell. Syst._ , 15(3), September 2025. ISSN 2160-6455. doi: 10.1145/3750052. URL https://doi.org/10.1145/3750052. 

- [108] Madhulika Srikumar, Kasia Chmielinski, Jacob Pratt, Carolyn Ashurst, Chloé Bakalar, William Bartholomew, Rishi Bommasani, Peter Cihon, Rebecca Crootof, Mia Hoffmann, Ruchika Joshi, Maarten Sap, and Caleb Withers. Prioritizing real-time failure detection in AI agents. Technical report, Partnership on AI, September 2025. URL https://partnershiponai.org/resource/ prioritizing-real-time-failure-detection-in-ai-agents/. 

- [109] Sarah Sterz, Kevin Baum, Sebastian Biewer, Holger Hermanns, Anne Lauber-Rönsberg, Philip Meinel, and Markus Langer. On the quest for effectiveness in human oversight: Interdisciplinary perspectives. In _Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency_ , FAccT ’24, page 2495–2507, New York, NY, USA, 2024. Association for Computing Machinery. ISBN 9798400704505. doi: 10.1145/3630106.3659051. URL https://doi.org/10.1145/3630106.3659051. 

- [110] Cole Stryker. Human-in-the-loop. IBM website (Think), 2025. URL https://www.ibm.com/ think/topics/human-in-the-loop. 

- [111] Siddharth Swaroop, Zana Buçinca, Krzysztof Z. Gajos, and Finale Doshi-Velez. Accuracytime tradeoffs in ai-assisted decision making under time pressure. In _Proceedings of the 29th International Conference on Intelligent User Interfaces_ , IUI ’24, page 138–154, New York, NY, USA, 2024. Association for Computing Machinery. ISBN 9798400705083. doi: 10.1145/3640543.3645206. URL https://doi.org/10.1145/3640543.3645206. 

- [112] Siddharth Swaroop, Zana Buçinca, Krzysztof Z. Gajos, and Finale Doshi-Velez. Personalising ai assistance based on overreliance rate in ai-assisted decision making. In _Proceedings of the 30th International Conference on Intelligent User Interfaces_ , IUI ’25, page 1107–1122, New York, NY, USA, 2025. Association for Computing Machinery. ISBN 9798400713064. doi: 10.1145/3708359.3712128. URL https://doi.org/10.1145/3708359.3712128. 

- [113] Michael Taggart. I used AI. it worked. I hated it. Taggart Tech website (blog), March 2026. URL https://taggart-tech.com/reckoning/. 

- [114] Shu Wen Tay, Paul Macdara Ryan, and C Anthony Ryan. Systems 1 and 2 thinking processes and cognitive reflection testing in medical students. _Canadian Medical Education Journal_ , 7 (2):e97–e103, October 2016. doi: 10.36834/cmej.36777. 

- [115] Violet Turri, Katelyn Morrison, Katherine-Marie Robinson, Collin Abidi, Adam Perer, Jodi Forlizzi, and Rachel Dzombak. Transparency in the wild: Navigating transparency in a deployed AI system to broaden need-finding approaches. In _Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency_ , FAccT ’24, page 1494–1514, New 

18 

York, NY, USA, 2024. Association for Computing Machinery. ISBN 9798400704505. doi: 10.1145/3630106.3658985. URL https://doi.org/10.1145/3630106.3658985. 

- [116] Anonymous Reddit User. The human in the loop is a lie we tell ourselves. Reddit website, 2026. URL https://www.reddit.com/r/ArtificialInteligence/comments/1qrbp5c/the_human_in_ the_loop_is_a_lie_we_tell_ourselves/. Accessed 2026-04-29. 

- [117] Mihaela Vorvoreanu, Samir Passi, Shipi Dhanorkar, Amy Heger, and Kathleen Walker. Fostering appropriate reliance on GenAI: Lessons learned from early research. Technical Report MSR-TR-2025-4, Microsoft, March 2025. URL https://www.microsoft.com/en-us/research/ publication/fostering-appropriate-reliance-on-genai-lessons-learned-from-early-research/. Accessed 2026-04-29. 

- [118] Xinru Wang and Ming Yin. Effects of explanations in AI-assisted decision making: Principles and comparisons. _ACM Trans. Interact. Intell. Syst._ , 12(4), November 2022. ISSN 2160-6455. doi: 10.1145/3519266. URL https://doi.org/10.1145/3519266. 

- [119] Andrew Williams and Paul Scharre. _Autonomous Systems: Issues for Defence Policymakers_ . DARPA, 10 2015. ISBN 9789284501939. URL https://www.researchgate.net/publication/ 282338125_Autonomous_Systems_Issues_for_Defence_Policymakers. 

- [120] Xingjiao Wu, Luwei Xiao, Yixuan Sun, Junhang Zhang, Tianlong Ma, and Liang He. A survey of human-in-the-loop for machine learning. _Future Generation Computer Systems_ , 135:364–381, 2022. ISSN 0167-739X. doi: 10.1016/j.future.2022.05.014. URL https: //www.sciencedirect.com/science/article/pii/S0167739X22001790. 

- [121] Roman V. Yampolskiy. On monitorability of ai. _AI and Ethics_ , 5(1):689–707, Feb 2025. ISSN 2730-5961. doi: 10.1007/s43681-024-00420-x. URL https://doi.org/10.1007/ s43681-024-00420-x. 

- [122] Runlong Ye, Oliver Huang, Patrick Yung Kang Lee, Michael Liut, Carolina Nobre, and Ha-Kyung Kong. Reflexis: Supporting reflexivity and rigor in collaborative qualitative analysis though design for deliberation. In _Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems_ , CHI ’26, New York, NY, USA, 2026. Association for Computing Machinery. ISBN 9798400722783. doi: 10.1145/3772318.3791275. URL https://doi.org/10.1145/3772318.3791275. 

- [123] Chenlong Yin, Zeyang Sha, Shiwen Cui, Changhua Meng, and Zechao Li. The reasoning trap: How enhancing LLM reasoning amplifies tool hallucination. In Maria Liakata, Viviane P. Moreira, Jiajun Zhang, and David Jurgens, editors, _Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)_ , pages 8310–8328, San Diego, California, United States, July 2026. Association for Computational Linguistics. ISBN 979-8-89176-390-6. doi: 10.18653/v1/2026.acl-long.376. URL https://aclanthology. org/2026.acl-long.376/. 

- [124] Rongjun Yu. Stress potentiates decision biases: A stress induced deliberation-to-intuition (sidi) model. _Neurobiology of Stress_ , 3:83–95, 2016. ISSN 2352-2895. doi: 10.1016/j.ynstr.2015.12. 006. URL https://www.sciencedirect.com/science/article/pii/S2352289515300187. 

- [125] Chunpeng Zhai, Santoso Wibowo, and Lily D. Li. The effects of over-reliance on AI dialogue systems on students’ cognitive abilities: A systematic review. _Smart Learning Environments_ , 11, 2024. doi: 10.1186/s40561-024-00316-7. 

- [126] Yunfeng Zhang, Q. Vera Liao, and Rachel K. E. Bellamy. Effect of confidence and explanation on accuracy and trust calibration in AI-assisted decision making. In _Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency_ , FAT* ’20, page 295–305, New York, NY, USA, 2020. Association for Computing Machinery. ISBN 9781450369367. doi: 10.1145/3351095.3372852. URL https://doi.org/10.1145/3351095.3372852. 

19 

# **A Solutions visuals** 



<!-- Start of picture text -->
Pre-commitment mechanisms<br>Delay-and-choice mechanisms<br>Strategic friction<br>Reasoning probes<br>Action gating<br>Bounded autonomy<br>Batch review<br>Decision design<br>Automated pre-checks<br>Supportive interfaces<br>Time-based signatures<br>Override signatures<br>Evidence-seeking signatures<br>Behavioral monitoring Guardian agents<br>Canaries<br>Style-fatigue covariance<br>Audits<br>Domain skill maintenance<br>Trainings and<br>Critical evaluation training<br>exercises<br>Self-monitoring training<br>Workload and Enforced breaks<br>scheduling Rotations<br>Assigning roles<br>Role design Separating roles<br>Aligning incentives<br><!-- End of picture text -->

Figure 2: Solutions for supporting effective AI agent oversight, organized by category. 

20 

|**Primary Implementer**|**Developer**|**B**|**oth**||**Deployer**||
|---|---|---|---|---|---|---|
|**Goal**|Strategic<br>friction|Decision<br>design|Behavioral<br>Monitoring|Trainings &<br>Exercises|Workload<br>& Schedul-<br>ing|Role design|
|Preventing automationbias|✓|✓|✓|✓||✓|
|Preventing fatigue|✓|✓|✓|✓|✓||
|Preventing overreliance|✓|✓|✓|✓|✓|✓|
|Preventing cognitive over-<br>load|✓|✓|✓|✓|✓||
|Supporting judgement|✓|✓|✓|✓||✓|
|Supporting engagement|✓|✓|✓|✓|✓||



Table 2: Organizing device we developed in our solution search, informing our categorization and further guiding our search and solution proposals as we sought to fill gaps. Checks mark solutions we describe in Section 5. 



<!-- Start of picture text -->
Development Deployment<br>Design-level affordances Organizational protocols<br>Strategic friction Decision Design<br>Engaging Decision Design Behavioral monitoring<br>oversight<br>In-the-moment Behavioral monitoring Workload & scheduling<br>attention<br>Trainings & exercises<br>Role design<br>Maintaining<br>skills<br>Long-term Audits<br>capacity<br><!-- End of picture text -->

Figure 3: Summary of potential solutions described. Interventions span development and deployment, and two types of cognitive support: engaging oversight in the moment, maintaining skills long-term. 

21 

# **B The cognitive degradation of extended use of external sources** 



Figure 4: The popular comic xkcd humorously captured how building up a reliance on external systems for knowledge can destroy our understanding of basic concepts. 

22 

