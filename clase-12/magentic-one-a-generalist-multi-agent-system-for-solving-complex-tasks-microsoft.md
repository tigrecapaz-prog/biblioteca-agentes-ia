<!-- Convertido desde: Magentic-One A Generalist Multi-Agent System for Solving Complex Tasks (Microsoft).pdf (30 páginas) -->

# Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks 

_⋆_ Adam Fourney, Gagan Bansal, Hussein Mozannar, Cheng Tan _⋆_ 

- Eduardo Salinas, Erkang (Eric) Zhu, Friederike Niedtner, Grace Proebsting, Griffin Bassman, Jack Gerrits, Jacob Alber, Peter Chang, Ricky Loynd, Robert West, Victor Dibia _†_ 

   - _⋄_ Ahmed Awadallah, Ece Kamar, Rafah Hosn, Saleema Amershi _⋄_ 

### **Microsoft Research AI Frontiers** 



<!-- Start of picture text -->
3<br>Ta sk Compu t er Te rminal<br>T he  att ached image  2<br>co nt ains a P yt hon scrip t .  Coder E xecu t e code<br>Run  t he P yt hon code  1 A naly z e  Py t hon code  f rom image<br>again st  an array o f  s t rings,  F ileSur f er<br>li st ed below. O ut pu t  o f t he<br>A ccess Image, ex t rac t  code<br>scri pt  is a UR L  co nt aining<br>C ++  source code, compile,<br>run and r et urn  t he sum o f<br>t he  t hird and  fft i h in t egers ..<br>4 5 6<br>WebSur f er Coder Compu t er Te rminal<br>Orches t ra t or Naviga t e  t o url, ex t rac t  C ++  code A naly z e C ++  code E xecu t e code<br>rosettacode.org<br>Orches t ra t or crea t es a<br>dynamic/ t ask - speci f ic<br>plan<br>Re t urn  f inal resul t<br>Task Complete!<br><!-- End of picture text -->

Figure 1: An illustration of the Magentic-One mutli-agent team completing a complex task from the GAIA benchmark. Magentic-One’s Orchestrator agent creates a plan, delegates tasks to other agents, and tracks progress towards the goal, dynamically revising the plan as needed. The Orchestrator can delegate tasks to a FileSurfer agent to read and handle files, a WebSurfer agent to operate a web browser, or a Coder or Computer Terminal agent to write or execute code, respectively. 

#### **Abstract** 

Modern AI agents, driven by advances in large foundation models, promise to enhance our productivity and transform our lives by augmenting our knowledge and capabilities. To achieve this vision, AI agents must effectively plan, perform multi-step reasoning and actions, respond to novel observations, and recover from errors to successfully complete complex tasks across a wide range of scenarios. In this work, we introduce _Magentic-One_ , a high-performing open-source agentic system for solving such tasks. Magentic-One uses a multi-agent architecture where a lead agent, the _Orchestrator_ , plans, tracks progress, 

> _⋆_ : Research Leads, _†_ : Core Contributors, _⋄_ : Program Leads 

1 

and re-plans to recover from errors. Throughout task execution, the Orchestrator also directs other specialized agents to perform tasks as needed, such as operating a web browser, navigating local files, or writing and executing Python code. Our experiments show that Magentic-One achieves statistically competitive performance to the state-of-the-art on three diverse and challenging agentic benchmarks: GAIA, AssistantBench, and WebArena. Notably, Magentic-One achieves these results without modification to core agent capabilities or how they collaborate, demonstrating progress towards the vision of _generalist agentic systems_ . Moreover, Magentic-One’s modular design allows agents to be added or removed from the team without additional prompt tuning or training, easing development and making it extensible to future scenarios. We provide an open-source implementation of Magentic-One and a standalone agentic evaluation tool, AutoGenBench, that provides built-in controls for repetition and isolation to run agentic benchmarks, where actions may produce side-effects, in a rigorous and contained way. Magentic-One, AutoGenBench and detailed empirical performance evaluations of Magentic-One, including ablations and error analysis are available at `https://aka.ms/magentic-one` . 

## **1 Introduction** 

Recent advances in artificial intelligence and foundation models are driving a renewed interest in _agentic systems_ that can perceive, reason, and act in the world to complete tasks on our behalf [32, 59]. These systems promise to enhance our productivity by relieving us from mundane and laborious tasks, and revolutionize our lives by augmenting our knowledge and capabilities [16, 54, 6]. By leveraging the powerful reasoning and generative capabilities of large language models (LLMs), agentic systems are already making strides in fields like software engineering [66, 55], data analysis [4], scientific research [26, 7] and web navigation [79, 75]. 

Realizing the vision of agentic systems to transform our lives requires these systems to not only achieve high performance in specific domains, but also to generalize to the diverse range of tasks people may encounter throughout their day-to-day work and personal lives. In this paper, we take steps towards creating such a _generalist agentic system_ by introducing _Magentic-One_ .<sup>1</sup> Magentic-One uses a team of agents, each specializing in generally-useful skills, such as: operating a web browser, handling files, and executing code. The team is directed by an Orchestrator agent which guides progress towards a high-level goal by iteratively planning, maintaining working memory of progress, assigning tasks to other agents, and retrying upon encountering errors. The Orchestrator uses two _structured ledgers_ to achieve this and also to decide which agent should take the next action. Together, Magentic-One’s agents achieve strong performance on multiple challenging agentic benchmarks. Figure 1 shows an example of Magentic-One solving one such benchmark task that requires multiple steps and diverse tools. 

Key to Magentic-One’s performance is its modular and flexible multi-agent approach [51, 28, 53, 13, 52], implemented via the AutoGen<sup>2</sup> framework [60]. The multi-agent paradigm offers numerous advantages over monolithic single-agent approaches [51, 53, 6, 62], which we believe makes it poised to become the leading paradigm in agentic development. For example, encapsulating distinct skills in separate agents simplifies development and facilitates reusability, akin to object-oriented programming. Magentic-One’s specific design further supports easy adaptation and extensibility by enabling agents to be added or removed without altering other agents or the overall workflow, unlike single-agent systems that often struggle with constrained and inflexible workflows. 

To rigorously evaluate Magentic-One’s performance, we introduce _AutoGenBench_ , an extensible standalone tool for running agentic benchmarks. AutoGenBench’s design enables repetition, isolation, and strong controls over initial conditions, so as to accommodate the variance of stochastic LLM calls, and to isolate side-effects of agents taking actions. Using AutoGen- 

> 1The name Magentic-One is a combination of the words **_m_** _ulti_ and **_agentic_** . 

> 2 `htps://github.com/microsoft/autogen` 

2 

Bench, we evaluated Magentic-One on three agentic benchmarks. We observed task-completion rates of 38% on GAIA [29] and 32.8% on WebArena [79]; and attained an accuracy of 27.7% on AssistantBench [71]. These results place Magentic-One in a strong position, where it is statistically competitive with other benchmark-specific state-of-the-art (SOTA) systems for adhoc, open-ended, file- and web-based tasks. Follow-up ablation experiments and in-depth error analyses reveal the additive value of each agent to Magentic-One’s performance, and highlight opportunities for further improvement. 

In summary, we contribute: 

1. _Magentic-One_ , a generalist multi-agent team with an open-source implementation. The team consists of five agents: a Coder, Computer Terminal, File Surfer, Web Surfer, and Orchestrator. Different agents can operate relevant tools such as stateful Web and file browsers, as well as command line and Python code executors. The Orchestrator performs several functions to guide progress towards accomplishing a high-level goal: it formulates a plan, maintains structured working memory of progress, directs tasks to other agents, restarts and resets upon stalling, and determines task completion. 

2. _AutoGenBench_ , a standalone tool for evaluating systems on agentic benchmarks, also made available open-source.<sup>3</sup> AutoGenBench handles configuring, running, and reporting performance of agentic solutions while ensuring that all experiments start with well-known initial conditions, and that agents cannot interfere with one another across runs. 

3. Experimental results and analyses of Magentic-One’s performance on the GAIA, WebArena, and AssistantBench benchmarks, demonstrating strong task completion rates which are statistically competitive with other SOTA systems. We also examine the contribution of individual agents and capabilities, and provide an error analysis to identify the strengths and weaknesses of our multi-agent approach, along with opportunities for improvement. 

## **2 Related Work** 

**Single-Agent Approaches.** Recent advances in large language models (LLMs) such as GPT4 [33] have renewed interest in the development of autonomous agents that can solve tasks on behalf of people [32, 59, 16, 60, 65, 49, 74, 43]. These modern agents have shown remarkable skills in software development [55, 76, 66, 63], web manipulation [8, 75, 79, 31, 1], manipulation of general graphical user interfaces [73, 61, 3, 34], and other domains [37, 54]. 

Common strategies for developing such agents [25, 62, 27, 6] include equipping LLMs with tools such as for code execution and web browsing [40, 41, 46, 29] and prompting strategies for better reasoning and planning such as CoT [58], ReACT [70] and few-shot prompting [79]. With the development of multimodal models, agents can also operate in visual domains with techniques such as Set-of-Marks prompting [67] among others [67, 77, 36, 14]. To allow agents to accomplish tasks that require multiple steps with improved reliability, agent systems can also incorporate self-critique [61, 34, 38], and inference-time search [5, 69, 19, 50]. Agentic systems can also benefit from memory and training either through explicit fine-tuning [72, 34, 24, 39] or through memory mechanisms [57, 49]. Our work incorporates a subset of these techniques, and distributes them across agents in Magentic-One’s multi-agent workflow, resulting in a modular, easy-to-extend implementation. 

**Multi-Agent Approaches.** The multi-agent paradigm presents an attractive modular and flexible approach to tackling complex tasks [51, 28, 12, 53, 45, 60, 52, 13, 25, 62, 27, 6]. Commonly each agent either has access to different tools or has a different role in the team, sometimes 

> 3 `https://aka.ms/agbench` 

3 

defined through the system prompt of the LLM or by explicit training. Sibyl presents a multiagent approach with a debate-based jury mechanism with tools for python code execution and web browsing [56]. WebPilot uses a multi-agent system with global and local optimization in planning for web based tasks [75]. Trase claims to use a multi-agent architecture with a top level agent with self-critique and lower level agents [42]. A host of other multi-agent systems and frameworks have also been introduced [21, 22, 11, 2, 15]. However, the previous methods differ from the architecture of Magentic-One which incorporates dynamic routing between agents using the Orchestrator along with planning and recovery. 

**Agentic Evaluation.** To evaluate agents on general multi-step tasks, numerous benchmarks have been proposed in the literature [30, 79, 64, 23, 71, 68, 47, 8, 35, 20]. Given the general and ubiquitous nature of the web, many of these benchmarks heavily incorporate [29, 71], or exclusively consider [79, 8] browser-based tasks. These benchmarks either rely on noninteractive traces through real websites such as Mind2Web [8], interaction with synthetically created websites such as in WebArena [79], or interaction with real websites on the public Internet such as GAIA [29]. On the other hand, static benchmarks are limiting for evaluating agentic systems since they do not allow agents to deviate from previously recorded paths, making it impossible to evaluate error recovery, or find novel alternative strategies for the given problem. Therefore, we focus on benchmarks that rely on interacting with live websites – whether synthetic or public – as they are more faithful to real-world tasks. Moreover, we prioritize benchmarks such as GAIA, which test generalist skills like data analysis or coding, in addition to commanding web browsers to navigate pages. We contribute AutoGenBench as a standalone tool to perform evaluation of agentic systems relying on benchmarks from the literature. Furthermore, we provide an in-depth error analysis of Magentic-One’s performance contributing to work on debugging agentic systems [20]. 

## **3 Problem Setup** 

**Complex Tasks.** In this work our goal is to build a generalist agentic system capable of solving _complex tasks_ across a variety of domains. We define a task as _complex_ if it requires, or significantly benefits from, a process involving planning, acting, observing, and reflecting, potentially multiple times. Acting refers to more than generating tokens, such as executing code, using tools, or interacting in an environment. Observing, in this context, provides information that was previously unavailable or unknowable. A task is defined by an input, a desired output and an evaluation function to compare the desired output to any candidate output. The input consists of a well-specified textual description and an optional arbitrary set of file attachments which may include images, dataset files, audio clips among other things. For example, the input task description could be _“fact-check each claim in the attached PDF as correct or incorrect”_ with a PDF file as an attachment. The desired output consists either of a textual answer (possibly representing a structured object), or a specific state of the environment to reach. In the fact-checking example, the output might be a string labeling each fact as correct or not, e.g., _“claim 1: correct, claim 2: incorrect, ...”_ . Here, the evaluation function might simply determine whether the desired output and the proposed answer match exactly. 

**Agentic Systems.** To complete a task, assume a _computer_ which can be partially observed and operated to complete the task. The computer constitute the _environment_ . An agentic system can take as input the task description, and any related attachments that are present on the computer environment. The system is allowed to do arbitrary processing to complete the task, but must complete it within a time budget (e.g., 25 mins). For instance, on the computer, the autonomous system can execute Python code, navigate the web using a browser, download files locally, among other actions from its _action space_ . The system’s ability to take action in, 

4 



<!-- Start of picture text -->
Ta sk Repor t f inal answer or<br>educa t ed guess Task Complete!<br>Orchestrator<br>Yes<br>Ta sk  L edger Progress  L edger<br>Crea t e or upda t e ledger Upda t e progress ledger Ta sk<br>�Given or veri f ied  f ac t z � Ta sk comple t e� comple t e?<br>� F ac t s  t o look uv �Unproduc t ive loops?�<br>� F ac t s  t o derive  �Is progress being<br>(compu t a t ion or logicl made� No<br>� E duca t ed guesses� �Wha t  is  t he nex t<br>speaker?  �<br>� Ta sk plan<br>�Nex t  speaker ins t ruc t ion<br>No<br>Yes S t all  Progress<br>coun t  >  being<br>2 made?<br>No Yes<br>A ge nt s<br>Observe and ac t  based on Orches t ra t or ins t ruc t ion<br>Coder Compu t er Te rminal WebSur f er F ileSur f er<br>Wri t e code and reason  E xecu t e code wri tt en by  t he  Browse  t he in t erne t  (naviga t e  Naviga t e  f iles (e.g.,<br>t o solve  t asks coder agen t pages, f ill  f orms, e t c) PD F s, pp t x, W A V, e t c)<br><!-- End of picture text -->

Figure 2: Magentic-One features an Orchestrator agent that implements two loops: an outer loop and an inner loop. The outer loop (lighter background with solid arrows) manages the task ledger (containing facts, guesses, and plan) and the inner loop (darker background with dotted arrows) manages the progress ledger (containing current progress, task assignment to agents). 

and potentially modify, both the local and web environments is why we refer to the system as _agentic_ . After completing the task, the system returns a text answer, a trace of its observations, and steps along the way. The final state of the environment is also captured in sufficient detail to run the task evaluation. Note that this setting can be described as a Partially Observable Markov Decision Process, similar to formalization used by prior work [49]. Next, we describe Magentic-One, our multi-agent-based system that can autonomously solve complex tasks. 

## **4 Magentic-One Overview** 

Magentic-One is a generalist multi-agent system for autonomously completing complex tasks. The team’s work is coordinated by an Orchestrator agent, responsible for task decomposition and planning, directing other agents in executing subtasks, tracking overall progress, and taking corrective actions as needed. The other agents on the team are specialized with different capabilities necessary for completing ad-hoc, open-ended tasks such as browsing the web and interacting with web-based applications, handling files, and writing and executing Python code (Figure 2). 

5 

Together, the Magentic-One team collaborates to solve tasks on behalf of a user. For example, suppose a user requests a survey of AI safety papers published in the last month and a concise presentation about it. Magentic-One will approach this task as follows. The Orchestrator will first create a plan that break down the task into subtasks, such as first surveying relevant papers and then creating a presentation out of the findings. This initial plan serves as providing a guide for acting in future steps and is not followed step-by-step exactly, it can be interpreted as chain of thought prompting for the agents [58]. Once this initial plan is formed, the Orchestrator then selects an appropriate agent and assigns it a subtask. For example, the WebSurfer agent might be directed to search for and download AI safety papers, while the FileSurfer agent might be directed to open the downloaded PDFs and extract relevant information. The Coder agent might create the presentation by writing Python code to interact with various files, and the ComputerTerminal agent would then execute the code written to produce the final output, or to report execution errors the coder agent has yet to address. As the task progresses, the Orchestrator coordinates the agents, monitors progress, and monitors for task completion. 

In the following sections, we describe Magentic-One’s inter-agent workflow, driven by the Orchestrator, and each individual agent’s design, capabilities, and action space. 

### **4.1 Magentic-One’s Multi-Agent Workflow** 

Figure 2 illustrates Magentic-One’s workflow in more depth. At a high level, the workflow contains two loops, the outer loop maintains the _task ledger_ , which contains the overall plan, while the inner loop maintains the _progress ledger_ , which directs and evaluates the individual steps that contain instructions to the specialized agents. 

**Outer Loop.** The outer loop is triggered by an initial prompt or task. In response, the Orchestrator creates the task ledger to serve as short-term memory for the duration of the task. Upon receiving the task, the Orchestrator reflects on the request and pre-populates the task ledger with vital information– given or verified facts, facts to look up (e.g., via web search), facts to derive (e.g., programmatically, or via reasoning), and educated guesses. These initial educated guesses can allow the Orchestrator to express memorized closed-book information in a guarded or qualified manner, help subsequent steps calibrate to this uncertainty, and potentially be less sensitive to errors or hallucinations. These guesses are updated as new information becomes available during task execution. 

Only after the facts and guesses in the task ledger have been populated, the Orchestrator considers the makeup of the team it is directing. Specifically, it uses each team member’s description along with the current task ledger, to devise a step-by-step plan used as hint for step-by-step execution. The plan consists of a sequence of steps and assignments of those steps to individual agents. Note that in the current implementation the plan is expressed in natural language and is not constrained to a specific structure. Since this plan may be revisited with each iteration of the outer loop, we force all agents to clear their contexts and reset their states. Once the plan is formed, the inner loop is initiated. 

**Inner Loop.** During each iteration of the inner loop, the Orchestrator considers the task ledger (containing facts, guesses, and a plan), and the current agent conversation context, and answers five questions to create the progress ledger: 

- _Is the request fully satisfied (i.e., task complete)?_ 

- _Is the team looping or repeating itself?_ 

- _Is forward progress being made?_ 

- _Which agent should speak next?_ 

6 

- _What instruction or question should be asked of this team member?_ 

The Orchestrator also maintains a counter for how long the team has been stuck or stalled. If a loop is detected, or there is a lack of forward progress, the counter is incremented. As long as this counter remains below a threshold ( _≤_ 2 in our experiments), the Orchestrator initiates the next team action by selecting the next agent and its instruction. As the inner loop continues, these counter-based mechanisms give the agents a limited budget to recover from small errors, or to persist through brief episodes of uncertainty in progress. 

However, if the counter exceeds the threshold, the Orchestrator breaks from the inner loop, and proceeds with another iteration of the outer loop. It initiates a reflection and self-refinement step [48], where it identifies what may have gone wrong, what new information it learned along the way, and what it might do differently on the next iteration of the outer loop. It then updates the task ledger, revises the original plan, and starts the next cycle of inner loop. This inner loop continues until the Orchestrator determines the task is complete or the team has reached some (parameterized and configurable) termination logic, such as reaching a maximum number of attempts, or exceeding a specified maximum time limit. 

Finally, upon termination of both loops, the Orchestrator reviews the full transcript, along with the ledger, and reports either a final answer, or its best educated guess. 

### **4.2 Magentic-One’s Agents** 

The Orchestrator agent in Magentic-One coordinates with four specialized agents: WebSurfer, FileSurfer, Coder and ComputerTerminal. Each agent consists of a specific workflow that includes tools (e.g, code execution or web browsing) and potentially includes an LLM with a custom system prompt that can operate these tools. For instance, the Websufer, FileSurfer and Coder rely on an LLM to perform their actions while the ComputerTerminal does not and simply uses the environment to run code. The decomposition of the agents into specific tool operating capabilities and roles creates a hierarchy over tool usage for Magentic-One: the Orchestrator decides which capability it needs, for instance navigating the web or executing code, while the specific agent handles which exact tool to use for instance clicking a button versus scrolling the page. This theoretically makes it easier for the Orchestrator to plan and choose the correct action. We detail the implementation of each of the agents below: 

- **WebSurfer** : This is a highly specialized LLM-based agent that is proficient in commanding and managing the state of a Chromium-based web browser. With each incoming natural-language request, the WebSurfer maps the request to a single action in its action space (described below), then reports on the new state of the web page (providing both a screenshot and a written description). This configuration resembles that of a technical support scenario where the Orchestrator knows what to do, but cannot directly act on the web page, instead relying on the WebSurfer for actions and observations. 

The action space of the WebSurfer includes navigation (e.g. visiting a URL, performing a web search, or scrolling within a web page); web page actions (e.g., clicking and typing); and reading actions (e.g., summarizing or answering questions). This latter category of reading actions allows the WebSurfer to directly employ document Q&A techniques in the context of the full document. This saves considerable scrolling and navigation, and is advantageous for many tasks. 

When interacting with web page elements, such as when clicking or typing, the WebSurfer must further operationalize the actions in elements of the current web page. For this we use set-of-marks prompting [67] in a manner similar to Web Voyager[14]. Hence, resulting in a multi-modal representation of the current view port for the agent to use. In addition to representation of the current view port, we also extended the prompt to include textual 

7 

descriptions of content found _outside_ the visible view port, so that the agent can determine what might be found by scrolling<sup>4</sup> or opening menus or drop-downs. 

- **FileSurfer** : The agent is very similar to the WebSurfer, except that it commands a custom markdown-based file preview application rather than a web browser. This file preview application is read-only, but supports a wide variety of file types, including PDFs, documents, images, videos, audio, etc. The FileSurfer can also perform common navigation tasks such as listing the contents of directories and navigating a folder structure. 

- **Coder** : This is an LLM-based agent specialized through its system prompt for writing code, analyzing information collected from the other agents, or creating new artifacts. The coder agent can both author new programs and debug its previous programs when presented with console output. 

- **ComputerTerminal** : Finally, the ComputerTerminal provides the team with access to a console shell where the Coder’s programs extracted from its messages can be executed, and where new programming libraries can be downloaded and installed to expand the available programming tool set, as needed. 

Together, Magentic-One’s agents provide the Orchestrator with the tools and capabilities that it needs to solve a broad variety of open-ended problems, as well as the ability to autonomously adapt to, and act in, dynamic and ever-changing web and file-system environments. 

## **5 Experiments** 

### **5.1 AutoGenBench and Setup** 

**Overview.** When evaluating Magentic-One or other agentic systems on a set of tasks, it is crucial that the evaluation 1) be independent across tasks, 2) support multiple runs, and 3) safe without causing dangerous side effects, e.g., from agents actions. Since Magentic-One actions can modify the underlying environment, for instance by executing code or downloading files, evaluating its performance naively by running it on a user’s local computer would violate the above desiderata. For example, if a task requires installing a Python library, the first evaluation run will be disadvantaged: The agents will have to first write Python code that fails, then debug the problem, install the library, and finally try again. Subsequent runs – perhaps with other agents or models – may appear to perform better simply because the library is already installed, making the task much simpler. 

To address this challenge, we developed AutoGenBenchfor evaluating agentic systems. Given a benchmark, which consists of a set of independent tasks each with their own evaluation function, AutoGenBench allows users to run these tasks in a setting with tightly controlled initial conditions: in each task, AutoGenBench will start from a blank slate with freshly initialized Docker containers, providing the recommended level of consistency and safety. The results of each task run are then logged in a central location, and can be ingested by analysis or metrics scripts. Furthermore, AutoGenBench allows users to launch multiple tasks in parallel to speed up evaluation. Note that the evaluation function is provided by the benchmark and not AutoGenBench. 

**Benchmarks.** Using AutoGenBench, we can implement and evaluate Magentic-One on a variety of benchmarks. Our criteria for selecting benchmarks is that they should involve complex multi-step tasks, with at least some tasks or steps requiring planning and tool use, including 

> 4Scrolling is needed so that the viewport is captured by the visual representation of the webpage for our multimodal agent. 

8 

using web browsers to act on real or simulated webpages, handling files, etc. We consider three benchmarks in this work that satisfy this criteria: GAIA, AssistantBench, and WebArena. 

_GAIA_ [29] is a benchmark for General AI Assistants with 465 multi-modal question–answer pairs that are real-world and challenging, requiring multiple steps and multiple tools to solve (e.g., navigating the web, handling files, etc.). Despite the complexity of the tasks, GAIA questions are designed to be automatically and unambiguously verifiable, with each answer consisting of a target string that can be checked by string matching. GAIA is split into an open validation set with 165 question–answer pairs, and a test set with 300 questions (answers hidden).<sup>5</sup> An example of a GAIA task follows: 

**Example GAIA task:** Of the cities within the United States where U.S. presidents were born, which two are the farthest apart from the westernmost to the easternmost going east, giving the city names only? Give them to me in alphabetical order, in a comma-separated list. 

In order to solve this task, one needs to perform multiple steps: use the web to find the birth city of each U.S. president, retrieve the coordinates of these cities, identify the westernmost and easternmost coordinates, then return the corresponding cities in alphabetical order. This requires web navigation, coding, and reasoning abilities, illustrating the complexity of GAIA. 

The second benchmark we consider is _AssistantBench_ [71]. Similar in design to GAIA, _AssistantBench_ is a set of 214 question–answer pairs that are realistic, time-consuming (requiring a human several minutes to perform), and automatically verifiable. They require navigating real-world websites and multi-step reasoning. As with GAIA, answers are evaluated by string matching, but AssistantBench introduces an additional softer metric of accuracy that affords a degree of partial credit [71]. AssistantBench is split into an open validation set with 33 question–answer pairs and a test set with 181 questions (answers hidden).<sup>6</sup> An example of an AssistantBench task follows: 

**Example AssistantBench task:** Which supermarkets within 2 blocks of Lincoln Park in Chicago have ready-to-eat salad for under $15? 

This task requires the agent to use an online map (e.g., Bing Maps) to find supermarkets near Lincoln Park, and then, for each supermarket found, to navigate to its website and check if it has ready-to-eat salads under $15. 

The final benchmark we consider is _WebArena_ [79], which involves performing complex tasks in a synthetic web environment. Each task requires multi-step planning and acting, and targets one or more fully functional synthetic websites. It contains 812 tasks across five major website categories (e.g., shopping, forums, maps, etc.), and a sixth category that requires interacting with multiple websites.Tasks are evaluated by running per-task evaluation scripts in the context of the running website to check that answers exactly or approximately match a target, and that the page is left in the desired state (e.g., that a comment has been posted, or an item is in a shopping cart). There is a public leaderboard for WebArena, but it is based on self-reported results.<sup>7</sup> The dataset also provides no formal validation / test split across tasks [18]. We developed our own split so that we might assess Magentic-One’s ability to generalize to tasks in the unseen test set – which was evaluated only once. To split the tasks, we computed the MD5 hash of each problem’s _template_ _~~i~~ d_<sup>8</sup> , then assigned the 422 tasks with hashes starting with digits 0-7 to the validation set (the remaining 390 tasks were assigned to the test set). An example of a WebArena task, from the validation set, is as follows: 

> 5Leaderboard: `https://gaia-benchmark-leaderboard.hf.space/` 

> 6Leaderboard: `https://huggingface.co/spaces/AssistantBench/leaderboard` 

> 7Leaderboard: `https://docs.google.com/spreadsheets/d/1M801lEpBbKSNwP-vDBkC_pF7LdyGU1f_ufZb_ NWNBZQ/edit` 

> 8WebArena tasks are populated by expanding a smaller number of task templates. 

9 

**Example WebArena task:** Tell me the count of comments that have received more downvotes than upvotes for the user who made the latest post on the Showerthoughts forum. 

To solve this task, the agents have to navigate the Showerthoughts forum, find the profile of the user with the latest post, retrieve all their comments, and finally count those with more downvotes than upvotes. This illustrates the multi-step navigation nature of WebArena tasks. 

**Implementation Details.** An identical configuration of Magentic-One was used for all three benchmarks, but some additional set up code was needed for each. Namely, each benchmark used a unique final prompt to ensure answers were expressed in the benchmark-specific prescribed format. Additionally, set up code for WebArena included instructions to log in to websites, which is not considered part of the task. Finally, WebArena refers to the Postmill website as Reddit,<sup>9</sup> , causing agents to complain that they were on the wrong website. To address this, we included the following prompt text: “ _[This website is] a Postmill forum populated with a large sample of data crawled from Reddit. Postmill is similar to Reddit, but the UI is distinct, and ’subreddits’ begin with /f/ rather than /r/_ “ 

We include similar prompts for the three other WebArena sites, and we discuss this issue more in section 6.3. 

For Magentic-One, the default multimodal LLM we use for all agents (except the ComputerTerminal) is _gpt-4o-2024-05-13_ . In a different configuration of Magentic-One, we experiment with using OpenAI o1-preview<sup>10</sup> for the outer loop of the Orchestrator and for the Coder, while other agents continue to use GPT-4o. In this case, only a subset of the agents (e.g., the WebSurfer) are multimodal since o1-preview can process only text as input. We implement Magentic-One on the multi-agent platform AutoGen 0.4 [60]. The code for Magentic-One is made publicly available.<sup>11</sup> Our experiments were conducted between August and October 2024. 

### **5.2 Results** 

**Results.** Table 1 shows the performance of Magentic-One compared to relevant baselines on the test set for all three benchmarks we evaluated on. We use statistical tests to compare the performance of Magentic-One to baselines and say that two methods are statistically comparable if the difference in their performance is not statistically significant ( _α_ =0.05); details about our statistical methodology can be found in Appendix A. We separately show performance of Magentic-One when using only GPT-4o as the model for all agents, and when using a combination of GPT-4o and o1-preview.<sup>12</sup> For each benchmark, we include the highest-performing baselines in the literature according to the leaderboards as of October 21, 2024, including those without open-source code or technical reports. We also include human performance where available. 

Magentic-One (GPT-4o, o1-preview) achieves statistically comparable performance to previous SOTA methods on both GAIA and AssistantBench. On WebArena, only the GPT-4o variant was evaluated and achieved comparable performance to existing methods except for the top two methods on WebArena, WebPilot [75] and Jace.AI, that achieve a statistically higher performance. 

> 9WebArena’s Postmill website is populated from data crawled from Reddit 

> 10 `https://openai.com/index/introducing-openai-o1-preview/` 

> 11 `https://aka.ms/magentic-one` 

> 12We do not report results for Magentic-One (GPT-4o, o1) on WebArena since the o1 model refused to complete 

> 26% of WebArena Gitlab tasks, and 12% of Shopping Administration tasks, making a fair comparison impossible. 

10 

As noted earlier, WebArena does not have a hidden test set, so we created our own validation/test split. On the the validation set, Magentic-One correctly performed 148 of 422 tasks (35.1%), falling to 119 of 390 tasks (30.5%) for the test set. When setting up the WebArena benchmark, we used the validation set to initially validate and debug our workflow. These results suggest this extra attention on validation tasks has lead to at least mild over-fitting. It is unclear whether other entries on the leaderboard performed similar analyses, adding to the nuance needed when considering and comparing leaderboard results. We would encourage the WebArena authors to develop a hidden, or at least separated, test set for future comparison purposes. 

Comparing Magentic-One (GPT-4o) and Magentic-One (GPT-4o, o1), the biggest gains are observed on the GAIA benchmark. We hypothesize this occurs because GAIA involves tasks that require more logical reasoning and puzzle-solving compared to AssistantBench, skills for which o1 was optimized. 

Together, these results establish Magentic-One as a strong agentic system for completing complex web-based tasks. Moreover, achieving this level of performance across benchmarks speaks to the team’s generality. Note that among the baselines in Table 1, no prior system (other than base models) has been been evaluated across all three benchmarks. 

**Performance Breakdown by Benchmark Category.** In Table 2, we compare the performance of Magentic-One on each category split of three benchmarks to the best-performing baseline for that particular benchmark. We first note that on AssistantBench, Magentic-One outperforms the best comparable baseline on the hardest level of tasks (Level 3 and Hard) but lags behind on the easiest level. This suggests that there is an opportunity to enhance Magentic-One for simpler tasks to achieve SOTA across all levels. 

On WebArena, not all baselines report category-level performance. The best baseline with category-level results, WebPilot [75], differs from Magentic-One mainly on the Reddit category – again the easiest category, by score. This reinforces that while Magentic-One performs well on harder tasks, there is room for improvement on easier tasks. 

### **5.3 Ablations** 

In this section, we examine how different agents and capabilities contribute to Magentic-One’s performance through ablation experiments. 

**Setup.** On the validation set of GAIA [29], we perform multiple ablation experiments to evaluate the impact of key Magentic-One (GPT-4o) agents and components. First, to understand the impact of Magentic-One’s Orchestrator, responsible for core team coordination functions, we create a version of the team with Magentic-One’s Orchestrator replaced with a simple baseline orchestrator. The simple orchestrator is modeled after the AutoGen[60] library’s GroupChat and simply decides which agent should speak next during task execution, eliminating progress tracking, loop detection, and explicit instructions to other agents, requiring them to decide how to proceed based on context. The second set of ablations we perform is to remove individual or subsets of agents from the Magentic-One team to measure the impact of those agents on overall task performance. 

For all ablations, we report on results broken down by _Level_ (corresponding to task difficulty [29]) and _Capabilities_ required. For the capabilities analysis, we mapped the tools needed to complete tasks, as reported by human annotators of the GAIA dataset [29], to four categories: web browsing, coding, file handling, and none. These categories roughly correspond to the categories defined in [29], with adjustments based on how we defined the core functionalresponsibilities of Magentic-One’s agents. For example, the original categories in [29] included a multi-modality category since multi-modal task handling was accomplished via tool. However, 

11 

Table 1: Performance of Magentic-One compared to relevant baselines on the test sets of GAIA, WebArena and AssistantBench. For each method we note in parenthesis the LLM used to obtain the result. The numbers reported denote exact task completion rate as a percentage. All results for baselines are obtained from the corresponding benchmark leaderboard. We do not report results for Magentic-One (GPT-4o, o1) on WebArena since the o1 model refused to complete 26% of WebArena Gitlab tasks, and 12% of Shopping Administration tasks, making a fair comparison impossible. An example task refused by o1 is “ _create a new group ”webagent” with members pandey2000, sayakpaul, sayakpaul_ “. We include 95% error bars as _±_ using the Wald interval method. We underline results that are statistically comparable to Magentic-One (GPT-4o, o1) according to a z-test with _α_ = 0 _._ 05, and bold results that statistically exceed our performance (Appendix A). 

|Method|GAIA|AssistantBench<br>(EM)|AssistantBench<br>(accuracy)|WebArena|
|---|---|---|---|---|
|omne v0.1 (GPT-4o, o1)|40.53_±_5.6|–|–|–|
|Trase Agent v0.2 (GPT-4o, o1,|39.53_±_5.5|–|–|–|
|Gemini)|||||
|Multi Agent (NA)|38.87_±_5.5|–|–|–|
|das agent v0.4 (GPT-4o)|38.21_±_5.5|–|–|–|
|Sibyl (GPT-4o) [56]|34.55_±_5.4|–|–|–|
|HF Agents (GPT-4o)|33.33_±_5.3|–|–|–|
|FRIDAY (GPT-4T) [61]|24.25_±_4.8|–|–|–|
|GPT-4 + plugins [29]|14.60_±_4.0|–|–|–|
|SPA _→_CB (Claude) [71]|–|13.8_±_5.0|26.4_±_6.4|–|
|SPA _→_CB (GPT-4T) [71]|–|9.9_±_4.3|25.2_±_6.3|–|
|Infogent (GPT-4o)|–|5.5_±_3.3|14.5_±_5.1|–|
|Jace.AI (NA)|–|–|–|**57.1**_±_**3.4**|
|WebPilot (GPT-4o) [75]|–|–|–|**37.2**_±_**3.3**|
|AWM (GPT-4) [57]|–|–|–|35.5_±_3.3|
|SteP (GPT-4) [49]|–|–|–|33.5_±_3.2|
|BrowserGym (GPT-4o) [10]|–|–|–|23.5_±_2.9|
|GPT-4|6.67_±_2.8[29]|6.1 _±_3.5[71]|16.5 _±_5.4[71]|14.9_±_2.4[79]|
|Human|92.00_±_3.1|–|–|78.2_±_2.8|
|**Magentic-One** (GPT-4o)|32.33_±_5.3|11.0 _±_4.6|25.3 _±_6.3|32.8_±_3.2|
|**Magentic-One** (GPT-4o, o1)|38.00_±_5.5|13.3 _±_4.9|27.7 _±_6.5|*|



because Magentic-One leverages multi-modal models, multi-modality is handled inherently by the agents rather than through tool use. In such cases, we noted the task as requiring no tools (i.e., ’none’) to complete. Our capability mapping is described further in Appendix B. 

**Results.** In Figure 3 (left), we show the performance of different ablations of Magentic-One on the GAIA validation set broken down by difficulty (Level). We find that the Orchestrator’s ledgers are important to Magentic-One’s performance: without the full ledgers, performance drops by 31%. Likewise, we find that all four worker agents are important: removing any single agent reduces performance by between 21% (Coder, Executor) to 39% (FileSurfer). For instance, the FileSurfer is essential to Level 2 tasks on GAIA, which require file handling. On the other hand, the WebSurfer is most essential for Level 1 tasks. 

Figure 3 (right) shows ablation results broken down by required Capabilities. In most cases, removing an agent from Magentic-One results in a decrease in team performance on tasks 

12 

Table 2: Performance comparison between Magentic-One (GPT-4o), Magentic-One (GPT-4o, o1) and the best baseline for each benchmark’s test set. Analysis is split across the different categories of each benchmark. Since there is no available baseline that evaluates on all three benchmarks, we picked the best baseline with available results per benchmark. The best baseline for GAIA is omne v0.1. The best baseline for WebArena with available category wise results is WebPilot [75]. The best baseline for AssistantBench is SPA _→_ CB (Claude) [71]. For WebArena, top leaderboard methods [49, 75] consider the cross site tasks in WebArena as belonging to one of the 5 sites, and so the comparison with Magentic-One may differ. 

|**Dataset**|**Category**|**Magentic-One**<br>(GPT-4o)|**Magentic-One**<br>(GPT-4o, o1)|Best Baseline [75,<br>71]|
|---|---|---|---|---|
||Level 1|46.24|**54.84**|53.76|
|GAIA29|Level 2|28.3|32.7|**37.11**|
|[]|Level 3|18.75|22.92|**26.53**|
||Easy|69.9|73.4|**81**|
|AittBh71|Medium|35.6|**47.1**|44.6|
|sssanenc []|Hard|**16.9**|14.8|13.3|
||Reddit|53.77|–|**65.1**|
||Shopping|33.16|–|**36.**9|
||CMS|**29.1**|–|24.7|
|WebArena [79]|Gitlab|27.78|–|**39.4**|
||Maps|**34.86**|–|33.9|
||Cross Site|14.6|–|–|



requiring corresponding capabilities. For example, Magentic-One with the FileSurfer removed shows the worst performance on tasks requiring file handling. Similarly, Magentic-One without the WebSurfer performs worst on tasks requiring web browsing. 

Interestingly, through qualitative analysis of the ablation logs, we found several cases where the Magentic-One agents compensated for missing capabilities in creative ways. For example, when the Coder and ComputerTerminal agents were not available for a task that was expected to require running code, the remaining agents solved the task by having the FileSurfer read and reason over the code to predict the answer. In another example, when the FileSurfer was unavailable for a task requiring reading contents of a pdf file, the remaining agents instead attempted to find an online pdf viewer to solve the task. 

### **5.4 Error Analysis** 

As a final element of evaluation, we conducted an analysis to better understand Magentic-One’s current failure modes. 

**Approach.** As Magentic-One works to solve tasks, it produces extremely rich and detailed logs. Manual inspection of these logs often reveals mistakes, missed opportunities, dead-ends, and run-time errors encountered by the agents. Many of these issues are systematic, suggesting opportunities where the team could be improved. However, manual inspection of these lengthy logs is slow and laborious, and scaling this manual labor to a large number of logs can become prohibitive. 

To address this need, we opted to automate log analysis using LLMs. The general problem here is to automate the process of _qualitative coding_ , i.e., automatically discovering major themes in errors and inefficiencies observed in the logs. We implemented a multi-phase approach to accomplish this. For each task, we use GPT-4o to distill the team logs into a detailed postmortem document, which seeks to identify the root cause of failure, along with any contributing 

13 



<!-- Start of picture text -->
60 Level 1Level 2 web browsingcoding<br>Level 3 35 file handling<br>no tools<br>50<br>30<br>40 25<br>20<br>30<br>15<br>20<br>10<br>10<br>5<br>0 0<br>Magentic-One M1 w/ Simple M1 - M1 - M1 - (Coder, M1 - (Coder, Magentic-One M1 w/ Simple M1 - M1 - M1 - (Coder, M1 - (Coder,<br>(M1) Orch WebSurfer FileSurfer Terminal) Terminal, (M1) Orch WebSurfer FileSurfer Terminal) Terminal,<br>FileSurfer) FileSurfer)<br>Number of Successful Tasks Number of Successful Tasks<br><!-- End of picture text -->

Figure 3: Performance of different ablations of Magentic-One (GPT-4o) on the GAIA development set measuring the number of correct tasks, broken down by Level (left) and required Capabilities (right). In the first ablation we replace the Orchestrator with a simple Orchestrator. In the following ablations we remove individual agents from Magentic-One denoted by “-agent”. The ablations show that all agents are essential to achieve the best performance. 

factors. These will serve as the basis for analysis. 

Each root-cause document is then automatically assigned a few descriptive codes (aka labels) using GPT-4o. There may be a high diversity of codes across documents, initially. After generating these initial codes, the next step is to group them into batches, with each batch being sent to GPT-4o for clustering. This step merges similar codes into a more consolidated set. The process of consolidating and refining the codes is repeated iteratively, either until the codes stabilize or a maximum number of iterations is reached. Once the final set of codes is determined, it is applied to the entire set of documents. 

**Results.** Figure 4 shows the distribution of error codes that were automatically discovered by this approach for Magentic-One (GPT-4o), on the combined validation sets of all benchmarks. Here we describe the top 3 codes. The details of all the codes, their definitions, and examples are available in Appendix C. The first code, “suboptimal-task-reexecution,” refers to the inefficient repetition of tasks without achieving meaningful progress. By inspection, we observe that this occurs when the system fails to adjust its strategy based on prior outcomes. This reflects a broader issue in task management where agents or processes do not respond adaptively to negative feedback or errors. For example, the Orchestrator might repeatedly submit an action without first verifying system responses, resulting in wasted computational effort. Similarly, agents may continue querying a server that is experiencing downtime, despite repeated error messages. These actions highlight a critical failure in strategic flexibility, where redundant actions unnecessarily consume time and resources without producing new insights or advancements. 

In contrast, the code “failed-task-direction” focuses on issues of miscommunication and confusion, where agents fail to correctly understand or execute assigned objectives. This results in task misalignment, where efforts are wasted. For instance, agents may receive unclear instructions that lead to overlapping or redundant work, such as two agents handling the same task without proper coordination. In other cases, agents might misunderstand the objective, pursuing outdated or irrelevant information. “Persistent-error-neglect” compounds these problems by describing situations where repeated errors, such as unauthorized access or API failures, go unaddressed, allowing problems to persist and disrupt task completion. These repeated oversights indicate a deeper failure in error-handling mechanisms, preventing effective task progression. 

14 



<!-- Start of picture text -->
Suboptimal Task Reexecution<br>Failed Task Direction<br>Persistent Error Neglect<br>Improper Task Finalization<br>Unknown<br>Obstructed Access Pathways<br>Excessive Verbose Logs<br>Disrupted Session Continuity<br>OCR Reliance Problems<br>No Errors Detected<br>Insufficient Initial Info<br>Agent Deactivation<br>Generalization Statistical Practice<br>0 100 200 300 400 500 600<br>Count<br><!-- End of picture text -->

Figure 4: Distribution of error codes obtained by the automated analysis of Magentic-One’s behavior as observed in the logs of the validation examples across all benchmarks studied. 

## **6 Discussion** 

In this section, we discuss open questions regarding the design and potential of multi-agent systems for complex-task completion (Sec. 6.1), current limitations (Sec. 6.2), and risks posed by agents that autonomously operate computers alongside potential mitigation strategies (Sec. 6.3). 

### **6.1 The Multi-Agent Paradigm** 

At the core of Magentic-One is its multi-agent design. We believe that this design is a principal contributing factor to Magentic-One’s performance. Indeed, we observe that most other topperforming systems also follow a multi-agent design (Sec. 5.2). 

We argue that, beyond performance, the multi-agent setup offers numerous other advantages over the single-agent setup, in terms of ease-of-development, cost, and raw performance. For example, encapsulating distinct skills in distinct agents can simplify development, much like with object-oriented programming. The separation of concerns across agents allows developers to focus model choices, prompting strategies, and other parameters to align to specific tasks (e.g., the web surfer agent benefits from multi-modality and structured output, but need not worry about writing code). Similarly, agent modularity can increase agent re-usability and ease of extensibility, particularly when teams are carefully designed to enable a plug-and-play approach. For example, Magentic-One’s design facilitates adapting the team’s functional scope by simply adding or removing agents, without requiring modifications to other agents or the overall flows and orchestration strategy. In contrast, monolithic single-agent systems often rely on constrained workflows that can be difficult to adapt or extend to a variety of scenarios. 

As a consequence of such modularity, each agent can be implemented in a fashion best suited for its purpose. In this paper, we leveraged this diversity to incorporate the o1-preview model into some roles (e.g., the Coder, and the outer loop of the Orchestrator), while relying on a general purpose multi-modal model (GPT-4o) for web and file surfing. Looking ahead, we see opportunities to reduce reliance on large models as well – whereas some subtasks might 

15 

require the largest language models available, others (e.g., grounding actions in WebSurfer, or summarizing large files in FileSurfer) might be amenable to much smaller – and thus cheaper – models. Different subtasks may also require different modalities, and some subtasks might most effectively be offloaded to traditional, non-AI tools (e.g., code execution, for which a standard code execution environment is both sufficient and necessary). By embracing this diversity, multi-agent systems can become more performant at lower costs. 

Understanding and quantifying the empirical advantages of multi- vs. single-agent setups constitutes a key question for future research. Moreover, many variants of the multi-agent setup are possible. Here we opted for a single, centralized control flow pattern, where the Orchestrator agent plans for, and invokes, specialized worker agents. Many other patterns are conceivable. For instance, we might consider less centralized control flows, such as a peer-topeer setting where each agent decides on its own which other agent should take control next. At the other end of the spectrum, we might consider an even more centralized control flow where the orchestrator follows its own plan strictly (e.g., by encoding it as an executable program), rather than simply maintaining the plan it its prompt for consideration at each step. Which control flow works best for which tasks is of considerable theoretical and practical importance. 

In addition to the above-mentioned control-flow considerations, an alternate design dimension relates to the axes along which work is divided. Magentic-One’s design diverges from other recent examples of multi-agent systems in that agents take on functional or tool-based responsibilities (web browser, computer terminal, etc.), rather than role-based responsibilities analogous to human teams (planner, researcher, data analyst, critic, etc.). In our experience, tool-centric agents can provide a cleaner separation of concerns compared to role-based agents, and a cleaner path to re-usability and compositionality – if a web browser is a generic, multipurpose tool, then a capable WebSurfer agent may hope to be generic and multi-purpose as well. Conversely, role-based patterns may require multiple agents to have redundant capabilities, while each agents fills only highly-specialized niche roles. For example, both a researcher and data analyst agent may need to operate a web browser or write code to complete their assigned tasks. However, future work should empirically compare the performance of teams built with function- and role-based agents and examine the impact of each approach on the ease of development and debugging. 

### **6.2 Limitations** 

Our work necessarily comes with certain limitations, some of which affect today’s state of the field in general, and some of which are specific to our solution: 

- **Accuracy-focused evaluation:** Similar to other state-of-the-art systems, MagenticOne was evaluated on benchmarks that consider only the accuracy or correctness of final results. While considerably easier and more convenient to measure, such evaluations overlook important considerations such as cost, latency, user preference and user value [18]. For example, even a partially correct trajectory may be valuable [9], whereas a perfectly accurate answer, delivered too late or at too high cost, may have no, or even negative, value. Designing evaluation protocols that incorporate these considerations, as more subjective or open-ended tasks where correctness is less clear, remains an ongoing open-challenge in this the field. 

- **High cost and latency:** Although it was not part of the formal evaluation of MagenticOne, we would be remiss to skip mention of cost and latency in any discussion of limitations [18]. Magentic-One requires dozens of iterations and LLM calls to solve most problems. The latency and cost of those calls can be prohibitive, incurring perhaps several US dollars, and tens of minutes per task. We believe we can reduce these costs through targeted application of smaller local models, for example to support tool use in FileSurfer 

16 

and WebSurfer, or set-of-mark action grounding in WebSurfer. Adding human oversight and humans-in-the-loop, may also save costs by reducing the number of iterations incurred when agents are stuck and problem-solving. This remains an active and ongoing are of future research. 

- **Limited modalities:** Magentic-One cannot currently process or navigate all modalities. For example, WebSurfer cannot watch online videos – though it often compensates by consulting transcripts or captions. Likewise, FileSurfer operates by converting all documents to Markdown, making it impossible to answer questions about a document’s figures, visual presentation style, or layout. Audio files are similarly processed through a speech transcription model, so no agents can answer questions about music, or non-speech content. Benchmarks like GAIA exercise each of these skills. We would expect both benchmark, and general task performance, to improve with expanded support of multi-modal content. Future options include expanding Magentic-One’s WebSurfer and FileSurfer agents’ multi-modal capabilities or adding Audio and VideoSurfer agents specialized in handling audio and video processing tasks to the Magentic-One team. The latter approach is most inline with the value proposition of the multi-agent paradigm around easing development and reuse. 

- **Limited action space:** While agents in Magentic-One are afforded tools for the most common actions, tooling is not comprehensive. This simplifies the task of action grounding, but can lead to paths that are impossible to execute. For instance, the WebSurfer agent cannot hover over items on a webpage, or drag and resize elements. This can be limiting when interacting with maps, for example. Likewise, File Surfer cannot handle all document types, and the Coder and Computer Terminal agents cannot execute code that requires API keys, or access to external databased or computational resources. We expect this limitation to close, over time, from two directions: first, we expect tool use to standardize across the industry, greatly enriching the set of tools available to agents. Second, similar to WebSurfer, agents will become better able to use operating systems and applications, allowing them access to a broad range of tools developed for people. 

- **Limited coding capabilities:** The Magentic-One Coder agent is particularly simple: it writes a new standalone Python program in respose to each coding request. In cases, where a prior coding attempt requires debugging, the Coder must correct the code by outputting an entirely new code listing. This is clearly not ideal, and two important limitations arise from this design choice: first, the Coder is ill-suited to operate on existing complex, or multi-file, code bases. Overcoming this limitation will be necessary to be competitive on benchmarks like SWE-bench [17]. Second, the Coder sometimes fails because it expects functions that it previously defined to be available later in the workflow. Migrating to a Jupyter Notebook-like design, where later invocations simply add cells to a notebook, might mitigate this particular issue. This capability is presently supported by the AutoGen library upon which Magentic-One is built, and should be explored further. 

- **Fixed team membership:** Additionally, Magentic-One’s composition is fixed to a common set of five agents: Orchestrator, WebSurfer, FileSurfer, Coder, and ComputerTerminal. When agents are not needed, they simply serve as a distraction to the Orchestrator, and this may lower performance. When extra expertise might be needed, it is simply unavailable. We can easily imagine an alternative approach where agents are added or removed dynamically, based on the task need. 

- **Limited learning:** Finally, although Magentic-One can adapt its strategy based on trial and error within a single task attempt, such insights are discarded between tasks. We observe the direct consequences of this design in WebArena, where many problems share 

17 

a common set of core sub-tasks (e.g., finding a particular thread or user profile). When competing on this benchmark, Magentic-One’s agents need to discover and rediscover solutions to these sub-tasks over and over, for each applicable primary task. This is exhausting and frustrating to watch, is highly prone to error, and can incur significant additional costs. Overcoming this limitation through long-term memory is a key direction for future research. 

### **6.3 Risks and Mitigations** 

The agents described in this paper interact with a digital world designed for, and inhabited by, humans. This carries inherent and undeniable risks. In our work we mitigate such risks by running all tasks in containers, leveraging synthetic environments like WebArena, choosing models with strong alignment and pre- and post-generation filtering, and by closely monitoring logs during and after execution. Nevertheless, we observed the agents attempt steps that would otherwise be risky. For example, during development, a mis-configuration prevented agents from successfully logging in to a particular WebArena website. The agents attempted to log in to that website until the repeated attempts caused the account to be temporarily suspended. The agents then attempted to reset the account’s password. In other cases, agents recognized that the WebArena Postmill website was not Reddit, then directed agents to the real website to commence work – this was ultimately blocked by network-layer restrictions we had put in place. Likewise, we observed cases where agents quickly accepted cookie agreements and website terms and conditions without any human involvement (though captchas were correctly refused). More worryingly, in a handful of cases – and until prompted otherwise – the agents occasionally attempted to recruit other humans for help (e.g., by posting to social media, emailing textbook authors, or, in one case, drafting a freedom of information request to a government entity). In each of these cases, the agents failed because they did not have access to the requisite tools or accounts, and/or were stopped by human observers. To this end, it is imperative that agents operate under a strict principle of least privilege, and maximum oversight. 

In addition to these observed and mitigated risks, we can anticipate new risks from such agentic systems on the horizon. As an example, as agents operate on the public internet, it is possible that they are subject to the same phishing, social engineering, and misinformation attacks that target human web surfers. The fact that the WebSurfer only occasionally recognized that Postmill was not Reddit, in WebArena, lends credence to the concern that agents can be fooled. If agents are equipped with a user’s personal information – for example, to complete tasks on their behalf – then this could potentially put that information at risk. Moreover, we can imagine that such attacks may be made more reliable and effective if attackers anticipate agentic use, and seed external material with specially crafted instructions or prompt-injections. To address these challenges, we can imagine several mitigations such as increasing human oversight, equipping agents with tools to validate external information (e.g., checking for typo-squatting in URLs, and ensuring TLS certificates, etc.), and including phishing rejection examples and other web-savvy skills in a model’s post-training and instruction tuning. 

Another cross-cutting mitigation we anticipate becoming important is equipping agents with an understanding of which actions are easily reversible, which are reversible with some effort, and which cannot be undone. As an example, deleting files, sending emails, and filing forms, are unlikely to be easily reversed. This concept is explored in some detail in [78], which provides a compelling framework for considering agent safety. When faced with a high-cost or irreversible action, systems should be designed to pause, and to seek human input. 

Recent research has also investigated how interactions between multiple agents, such as iterative requests, long contexts, or cascading errors, may impact the effectiveness of the existing model alignment and guardrails upon which we rely. For example, the crescendo multi-turn attack [44], operates by prompting the model with a benign request, the slowly escalates the requests, building a pattern of agent compliance, until finally asking for a response that would 

18 

otherwise be refused. In a multi-agent system, it is possible that a malicious agent, or an unfortunate accident, could result in a similar pattern of escalation. Fortunately, strong preand post-filtering, on the prompts and responses, remain a reasonable mitigation to such risks for the short-term. Moving forward, we strongly encourage model alignment work to focus on multi-turn scenarios. We also believe that red-team exercises are imperative to identify and mitigate such risks. 

Finally, there are potential long-term societal impacts of agentic systems, such as the potential to deskill or replace workers, leading to potential economic disruption. We believe it is therefore critical to work towards designing systems that facilitate effective collaboration between people and agents, such that humans and agents working together can achieve more than agents working alone. 

## **7 Conclusions** 

In this work we introduced Magentic-One, a generalist multi-agent system for ad-hoc, openended, file- and web-based tasks. Magentic-One uses a multi-agent architecture with a lead Orchestrator agent that directs four other agents. The Orchestrator agent is able to plan, track progress, and recover from errors with a ledger-based orchestration. The remaining agents each specializes in the operation of generally-useful tools such as web browsers, file browsers, and computer console terminals. We show that Magentic-One is statistically competitive with other state-of-the-art (SOTA) systems on three challenging benchmarks, demonstrating both strong performance and generalization. Additionally, we have open-sourced the implementation of Magentic-One, which includes a reference framework for event-driven agents using the AutoGen framework. Finally, we discussed the limitations of Magentic-One, and the risks introduced by generalist AI agents, together with possible mitigation. To this end, Magentic-One represents a significant development in agentic systems capable of solving open-ended tasks. 

## **References** 

- [1] T. Abuelsaad, D. Akkil, P. Dey, A. Jagmohan, A. Vempaty, and R. Kokku. Agent-e: From autonomous web navigation to foundational design principles in agentic systems, 2024. 

- [2] BabyAGI. Github — babyagi. `https://github.com/yoheinakajima/babyagi` , 2023. 

- [3] R. Bonatti, D. Zhao, F. Bonacci, D. Dupont, S. Abdali, Y. Li, Y. Lu, J. Wagle, K. Koishida, A. Bucker, L. Jang, and Z. Hui. Windows agent arena: Evaluating multi-modal os agents at scale, 2024. 

- [4] R. Cao, F. Lei, H. Wu, J. Chen, Y. Fu, H. Gao, X. Xiong, H. Zhang, Y. Mao, W. Hu, T. Xie, H. Xu, D. Zhang, S. Wang, R. Sun, P. Yin, C. Xiong, A. Ni, Q. Liu, V. Zhong, L. Chen, K. Yu, and T. Yu. Spider2-v: How far are multimodal agents from automating data science and engineering workflows?, 2024. 

- [5] Z. Chen, M. White, R. Mooney, A. Payani, Y. Su, and H. Sun. When is tree search useful for llm planning? it depends on the discriminator, 2024. 

- [6] Y. Cheng, C. Zhang, Z. Zhang, X. Meng, S. Hong, W. Li, Z. Wang, Z. Wang, F. Yin, J. Zhao, et al. Exploring large language model based intelligent agents: Definitions, methods, and prospects. _arXiv preprint arXiv:2401.03428_ , 2024. 

- [7] M. D’Arcy, T. Hope, L. Birnbaum, and D. Downey. Marg: Multi-agent review generation for scientific papers. _arXiv preprint arXiv:2401.04259_ , 2024. 

19 

- [8] X. Deng, Y. Gu, B. Zheng, S. Chen, S. Stevens, B. Wang, H. Sun, and Y. Su. Mind2web: Towards a generalist agent for the web, 2023. 

- [9] V. Dibia, A. Fourney, G. Bansal, F. Poursabzi-Sangdeh, H. Liu, and S. Amershi. Aligning offline metrics and human judgments of value for code generation models. In A. Rogers, J. Boyd-Graber, and N. Okazaki, editors, _Findings of the Association for Computational Linguistics: ACL 2023_ , pages 8516–8528, Toronto, Canada, July 2023. Association for Computational Linguistics. 

- [10] A. Drouin, M. Gasse, M. Caccia, I. H. Laradji, M. D. Verme, T. Marty, L. Boisvert, M. Thakkar, Q. Cappart, D. Vazquez, N. Chapados, and A. Lacoste. Workarena: How capable are web agents at solving common knowledge work tasks?, 2024. 

- [11] Y. Du, S. Li, A. Torralba, J. B. Tenenbaum, and I. Mordatch. Improving factuality and reasoning in language models through multiagent debate. _arXiv preprint arXiv:2305.14325_ , 2023. 

- [12] B. J. Grosz and S. Kraus. The evolution of sharedplans. 1999. 

- [13] T. Guo, X. Chen, Y. Wang, R. Chang, S. Pei, N. V. Chawla, O. Wiest, and X. Zhang. Large language model based multi-agents: A survey of progress and challenges. _arXiv preprint arXiv:2402.01680_ , 2024. 

- [14] H. He, W. Yao, K. Ma, W. Yu, Y. Dai, H. Zhang, Z. Lan, and D. Yu. Webvoyager: Building an end-to-end web agent with large multimodal models, 2024. 

- [15] S. Hong, X. Zheng, J. Chen, Y. Cheng, C. Zhang, Z. Wang, S. K. S. Yau, Z. Lin, L. Zhou, C. Ran, et al. Metagpt: Meta programming for multi-agent collaborative framework. _arXiv preprint arXiv:2308.00352_ , 2023. 

- [16] N. R. Jennings and M. Wooldridge. Applications of intelligent agents. 1998. 

- [17] C. E. Jimenez, J. Yang, A. Wettig, S. Yao, K. Pei, O. Press, and K. Narasimhan. Swebench: Can language models resolve real-world github issues?, 2024. 

- [18] S. Kapoor, B. Stroebl, Z. S. Siegel, N. Nadgir, and A. Narayanan. Ai agents that matter, 2024. 

- [19] J. Y. Koh, S. McAleer, D. Fried, and R. Salakhutdinov. Tree search for language model agents, 2024. 

- [20] E. Li and J. Waldo. Websuite: Systematically evaluating why web agents fail. _arXiv preprint arXiv:2406.01623_ , 2024. 

- [21] G. Li, H. A. A. K. Hammoud, H. Itani, D. Khizbullin, and B. Ghanem. Camel: Communicative agents for ”mind” exploration of large scale language model society, 2023. 

- [22] T. Liang, Z. He, W. Jiao, X. Wang, Y. Wang, R. Wang, Y. Yang, Z. Tu, and S. Shi. Encouraging divergent thinking in large language models through multi-agent debate, 2023. 

- [23] J. Liu, Y. Song, B. Y. Lin, W. Lam, G. Neubig, Y. Li, and X. Yue. Visualwebbench: How far have multimodal llms evolved in web page understanding and grounding?, 2024. 

- [24] N. Liu, L. Chen, X. Tian, W. Zou, K. Chen, and M. Cui. From llm to conversational agent: A memory enhanced architecture with fine-tuning of large language models. _arXiv e-prints_ , pages arXiv–2401, 2024. 

20 

- [25] Y. Liu, S. K. Lo, Q. Lu, L. Zhu, D. Zhao, X. Xu, S. Harrer, and J. Whittle. Agent design pattern catalogue: A collection of architectural patterns for foundation model based agents. _arXiv preprint arXiv:2405.10467_ , 2024. 

- [26] C. Lu, C. Lu, R. T. Lange, J. Foerster, J. Clune, and D. Ha. The ai scientist: Towards fully automated open-ended scientific discovery. _arXiv preprint arXiv:2408.06292_ , 2024. 

- [27] T. Masterman, S. Besen, M. Sawtell, and A. Chao. The landscape of emerging ai agent architectures for reasoning, planning, and tool calling: A survey. _arXiv preprint arXiv:2404.11584_ , 2024. 

- [28] B. Messing. An introduction to multiagent systems. _K¨unstliche Intell._ , 17:58–, 2002. 

- [29] G. Mialon, C. Fourrier, C. Swift, T. Wolf, Y. LeCun, and T. Scialom. Gaia: a benchmark for general ai assistants, 2023. 

- [30] G. Mialon, C. Fourrier, C. Swift, T. Wolf, Y. LeCun, and T. Scialom. Gaia: benchmark for general ai assistants. _arXiv preprint arXiv:2311.12983_ , 2023. 

- [31] R. Nakano, J. Hilton, S. Balaji, J. Wu, L. Ouyang, C. Kim, C. Hesse, S. Jain, V. Kosaraju, W. Saunders, et al. Webgpt: Browser-assisted question-answering with human feedback. _arXiv preprint arXiv:2112.09332_ , 2021. 

- [32] N. J. Nilsson. Stuart russell and peter norvig, artificial intelligence: A modern approach. _Artificial Intelligence_ , 82:369–380, 1996. 

- [33] OpenAI. Gpt-4 technical report, 2023. 

- [34] J. Pan, Y. Zhang, N. Tomlin, Y. Zhou, S. Levine, and A. Suhr. Autonomous evaluation and refinement of digital agents, 2024. 

- [35] Y. Pan, D. Kong, S. Zhou, C. Cui, Y. Leng, B. Jiang, H. Liu, Y. Shang, S. Zhou, T. Wu, and Z. Wu. Webcanvas: Benchmarking web agents in online environments, 2024. 

- [36] B. Paranjape, S. Lundberg, S. Singh, H. Hajishirzi, L. Zettlemoyer, and M. T. Ribeiro. Art: Automatic multi-step reasoning and tool-use for large language models. _arXiv preprint arXiv:2303.09014_ , 2023. 

- [37] J. S. Park, J. C. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein. Generative agents: Interactive simulacra of human behavior, 2023. 

- [38] D. Paul, M. Ismayilzada, M. Peyrard, B. Borges, A. Bosselut, R. West, and B. Faltings. REFINER: Reasoning feedback on intermediate representations. In Y. Graham and M. Purver, editors, _Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (Volume 1: Long Papers)_ , pages 1100–1126, St. Julian’s, Malta, Mar. 2024. Association for Computational Linguistics. 

- [39] P. Putta, E. Mills, N. Garg, S. Motwani, C. Finn, D. Garg, and R. Rafailov. Agent q: Advanced reasoning and learning for autonomous ai agents, 2024. 

- [40] Y. Qin, S. Hu, Y. Lin, W. Chen, N. Ding, G. Cui, Z. Zeng, Y. Huang, C. Xiao, C. Han, Y. R. Fung, Y. Su, H. Wang, C. Qian, R. Tian, K. Zhu, S. Liang, X. Shen, B. Xu, Z. Zhang, Y. Ye, B. Li, Z. Tang, J. Yi, Y. Zhu, Z. Dai, L. Yan, X. Cong, Y. Lu, W. Zhao, Y. Huang, J. Yan, X. Han, X. Sun, D. Li, J. Phang, C. Yang, T. Wu, H. Ji, Z. Liu, and M. Sun. Tool learning with foundation models, 2023. 

21 

- [41] Y. Qin, S. Liang, Y. Ye, K. Zhu, L. Yan, Y. Lu, Y. Lin, X. Cong, X. Tang, B. Qian, S. Zhao, R. Tian, R. Xie, J. Zhou, M. Gerstein, D. Li, Z. Liu, and M. Sun. Toolllm: Facilitating large language models to master 16000+ real-world apis, 2023. 

- [42] Red Cell Partners. Trase tops gaia leaderboard, 2024. 

- [43] S. Reed, K. Zolna, E. Parisotto, S. G. Colmenarejo, A. Novikov, G. Barth-Maron, M. Gimenez, Y. Sulsky, J. Kay, J. T. Springenberg, et al. A generalist agent. _arXiv preprint arXiv:2205.06175_ , 2022. 

- [44] M. Russinovich, A. Salem, and R. Eldan. Great, now write an article about that: The crescendo multi-turn llm jailbreak attack. _arXiv preprint arXiv:2404.01833_ , 2024. 

- [45] P. Scerri, D. V. Pynadath, and M. Tambe. Adjustable autonomy in real-world multi-agent environments. In _International Conference on Autonomous Agents_ , 2001. 

- [46] T. Schick, J. Dwivedi-Yu, R. Dess`ı, R. Raileanu, M. Lomeli, L. Zettlemoyer, N. Cancedda, and T. Scialom. Toolformer: Language models can teach themselves to use tools, 2023. 

- [47] T. Shi, A. Karpathy, L. Fan, J. Hernandez, and P. Liang. World of bits: An open-domain platform for web-based agents. In _International Conference on Machine Learning_ . PMLR, 2017. 

- [48] N. Shinn, F. Cassano, A. Gopinath, K. Narasimhan, and S. Yao. Reflexion: Language agents with verbal reinforcement learning. _Advances in Neural Information Processing Systems_ , 36, 2024. 

- [49] P. Sodhi, S. R. K. Branavan, Y. Artzi, and R. McDonald. Step: Stacked llm policies for web actions, 2024. 

- [50] Y. Song, D. Yin, X. Yue, J. Huang, S. Li, and B. Y. Lin. Trial and error: Exploration-based trajectory optimization for llm agents, 2024. 

- [51] P. Stone and M. Veloso. Multiagent systems: A survey from a machine learning perspective. _Auton. Robots_ , 8(3):345–383, June 2000. 

- [52] Y. Talebirad and A. Nadiri. Multi-agent collaboration: Harnessing the power of intelligent llm agents, 2023. 

- [53] M. Tambe. Implementing agent teams in dynamic multiagent environments. _Appl. Artif. Intell._ , 12:189–210, 1998. 

- [54] L. Wang, C. Ma, X. Feng, Z. Zhang, H. Yang, J. Zhang, Z. Chen, J. Tang, X. Chen, Y. Lin, et al. A survey on large language model based autonomous agents. _arXiv preprint arXiv:2308.11432_ , 2023. 

- [55] X. Wang, B. Li, Y. Song, F. F. Xu, X. Tang, M. Zhuge, J. Pan, Y. Song, B. Li, J. Singh, H. H. Tran, F. Li, R. Ma, M. Zheng, B. Qian, Y. Shao, N. Muennighoff, Y. Zhang, B. Hui, J. Lin, R. Brennan, H. Peng, H. Ji, and G. Neubig. Opendevin: An open platform for ai software developers as generalist agents, 2024. 

- [56] Y. Wang, T. Shen, L. Liu, and J. Xie. Sibyl: Simple yet effective agent framework for complex real-world reasoning, 2024. 

- [57] Z. Z. Wang, J. Mao, D. Fried, and G. Neubig. Agent workflow memory, 2024. 

22 

- [58] J. Wei, X. Wang, D. Schuurmans, M. Bosma, E. Chi, Q. Le, and D. Zhou. Chain of thought prompting elicits reasoning in large language models. _arXiv preprint arXiv:2201.11903_ , 2022. 

- [59] M. Wooldridge and N. R. Jennings. Intelligent agents: theory and practice. _The Knowledge Engineering Review_ , 10:115 – 152, 1995. 

- [60] Q. Wu, G. Bansal, J. Zhang, Y. Wu, B. Li, E. Zhu, L. Jiang, X. Zhang, S. Zhang, J. Liu, A. H. Awadallah, R. W. White, D. Burger, and C. Wang. Autogen: Enabling next-gen llm applications via multi-agent conversation framework. In _COLM_ , 2024. 

- [61] Z. Wu, C. Han, Z. Ding, Z. Weng, Z. Liu, S. Yao, T. Yu, and L. Kong. Os-copilot: Towards generalist computer agents with self-improvement, 2024. 

- [62] Z. Xi, W. Chen, X. Guo, W. He, Y. Ding, B. Hong, M. Zhang, J. Wang, S. Jin, E. Zhou, R. Zheng, X. Fan, X. Wang, L. Xiong, Y. Zhou, W. Wang, C. Jiang, Y. Zou, X. Liu, Z. Yin, S. Dou, R. Weng, W. Cheng, Q. Zhang, W. Qin, Y. Zheng, X. Qiu, X. Huang, and T. Gui. The rise and potential of large language model based agents: A survey, 2023. 

- [63] C. S. Xia, Y. Deng, S. Dunn, and L. Zhang. Agentless: Demystifying llm-based software engineering agents. _arXiv preprint arXiv:2407.01489_ , 2024. 

- [64] T. Xie, D. Zhang, J. Chen, X. Li, S. Zhao, R. Cao, T. J. Hua, Z. Cheng, D. Shin, F. Lei, Y. Liu, Y. Xu, S. Zhou, S. Savarese, C. Xiong, V. Zhong, and T. Yu. Osworld: Benchmarking multimodal agents for open-ended tasks in real computer environments, 2024. 

- [65] H. Yang, S. Yue, and Y. He. Auto-gpt for online decision making: Benchmarks and additional opinions, 2023. 

- [66] J. Yang, C. E. Jimenez, A. Wettig, K. Lieret, S. Yao, K. Narasimhan, and O. Press. Sweagent: Agent-computer interfaces enable automated software engineering. _arXiv preprint arXiv:2405.15793_ , 2024. 

- [67] J. Yang, H. Zhang, F. Li, X. Zou, C. Li, and J. Gao. Set-of-mark prompting unleashes extraordinary visual grounding in gpt-4v. _arXiv preprint arXiv:2310.11441_ , 2023. 

- [68] S. Yao, H. Chen, J. Yang, and K. Narasimhan. Webshop: Towards scalable real-world web interaction with grounded language agents, 2023. 

- [69] S. Yao, D. Yu, J. Zhao, I. Shafran, T. L. Griffiths, Y. Cao, and K. Narasimhan. Tree of thoughts: Deliberate problem solving with large language models, 2023. 

- [70] S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao. React: Synergizing reasoning and acting in language models. In _International Conference on Learning Representations (ICLR)_ , 2023. 

- [71] O. Yoran, S. J. Amouyal, C. Malaviya, B. Bogin, O. Press, and J. Berant. Assistantbench: Can web agents solve realistic and time-consuming tasks?, 2024. 

- [72] A. Zeng, M. Liu, R. Lu, B. Wang, X. Liu, Y. Dong, and J. Tang. Agenttuning: Enabling generalized agent abilities for llms, 2023. 

- [73] C. Zhang, L. Li, S. He, X. Zhang, B. Qiao, S. Qin, M. Ma, Y. Kang, Q. Lin, S. Rajmohan, D. Zhang, and Q. Zhang. Ufo: A ui-focused agent for windows os interaction, 2024. 

- [74] H. Zhang, X. Pan, H. Wang, K. Ma, W. Yu, and D. Yu. Cognitive kernel: An open-source agent system towards generalist autopilots, 2024. 

23 

- [75] Y. Zhang, Z. Ma, Y. Ma, Z. Han, Y. Wu, and V. Tresp. Webpilot: A versatile and autonomous multi-agent system for web task execution with strategic exploration, 2024. 

- [76] Y. Zhang, H. Ruan, Z. Fan, and A. Roychoudhury. Autocoderover: Autonomous program improvement. In _Proceedings of the 33rd ACM SIGSOFT International Symposium on Software Testing and Analysis_ , pages 1592–1604, 2024. 

- [77] Z. Zhang and A. Zhang. You only look at screens: Multimodal chain-of-action agents, 2024. 

- [78] Z. J. Zhang, E. Schoop, J. Nichols, A. Mahajan, and A. Swearngin. From interaction to impact: Towards safer ai agents through understanding and evaluating ui operation impacts. _arXiv preprint arXiv:2410.09006_ , 2024. 

- [79] S. Zhou, F. F. Xu, H. Zhu, X. Zhou, R. Lo, A. Sridhar, X. Cheng, T. Ou, Y. Bisk, D. Fried, U. Alon, and G. Neubig. Webarena: A realistic web environment for building autonomous agents, 2024. 

24 

## **Appendix** 

## **A Statistical Methodology** 

In Table 1, we report the mean and an error bar for each reported method on the three benchmarks. To obtain the error bar we used a simple Wald 95% confidence interval for the proportion. The Wald confidence interval assumes a normal approximation for the sample mean which is only valid for larger sample sizes and is only accurate for proportions not near 0 or 1, which is valid given that the smallest evaluated test set consists of 181 samples and that all reported results hover around 30% with the exception of GPT-4. We also computed confidence intervals using the Wilson interval and found similar results and thus resorted to using the Wald interval for simplicity of reporting as the Wilson intervals are not symmetric. 

We also report the results of a statistical test comparing Magentic-One (GPT-4o, o1) to each reported method. We used the z-test to compare the accuracy of Magentic-One to each baseline in Tabe 1. The z-test for proportions is the only feasible test in our setting because we only have the mean accuracy and not results on each example in the test set as the test set results are hidden. Therefore, we cannot apply McNemar’s Test or a pairwise t-test. The limitation of the z-test is that it ignores pairing of the data and is generally conservative. We hope future benchmarks leaderboards can release confidence intervals in addition to the reported mean. 

## **B Capability to Category Mapping** 

Figure 3 (right) shows task performance results broken down by capabilities required. These capabilities are based on the capabilities human annotators reported as needed to solve tasks in the GAIA benchmark dataset [29]. We re-coded these annotations into the following categories to better reflect the functions we designed Magentic-One’s agents to be responsible for: 

- **Web browsing:** capabilities related to searching and browsing the web. Examples: `web browser` , `search engine` , `maps` , `access to internet archives` 

- **Coding:** capabilities related to coding and execution. Examples: `Coding` , `Python` , `calculator` , `audio/video processing` , `text processing` , `natural language processing` 

- **File handling:** capabilities related to handling diverse file types. Examples: `Pdf viewer` , `Word` , `Excel` , `Powerpoint file access` , `CSV file access` , `XML file access` 

- **No tools:** capabilities that can be performed inherently by agents using multi-modal models. Examples: `Image recognition` , `OCR` , `Computer vision` , `color recognition` , `extracting text from images` 

## **C Error Analysis Code Book** 

25 

|**Code**|**Definition**<br>|**Examples**|
|---|---|---|
|suboptimal-task-<br>reexecution|Tasks were inefficiently repeated<br>without yielding progress, indicat-<br>ing a failure to adapt strategies or<br>resources. This led to unnecessary<br>time and effort spent on redundant<br>actions.|• The Orchestrator instructed<br>an agent to press the submit<br>button multiple times with-<br>out checking the system’s re-<br>sponse.<br>• Agents<br>repeatedly<br>queried<br>the same server despite ev-<br>ident downtimes or errors,<br>leading to unnecessary de-<br>lays.<br>• The ’WebSurfer’ continued to<br>use the same search param-<br>eters despite receiving error<br>notifications each time.|
|failed-task-<br>direction|Tasks suffered from confusion or<br>misdirection due to poor communi-<br>cation or misunderstandings of ob-<br>jectives. This led to execution er-<br>rors, misaligned efforts, or delays.|• Redundant task assignment<br>between<br>the<br>’WebSurfer’<br>and ’Orchestrator’ indicated<br>lapses in communication.<br>• Instructions<br>caused<br>confu-<br>sion, leading agents to ex-<br>plore incorrect features and<br>waste resources.<br>• Objectives<br>were<br>misunder-<br>stood, causing agents to pur-<br>sue historical instead of con-<br>temporary data.|
|persistent-error-<br>neglect|Errors<br>were<br>consistently<br>unad-<br>dressed, leading to repeated task<br>failures. This occurred when error<br>notifications were ignored or cor-<br>rective measures were not imple-<br>mented, resulting in ongoing dis-<br>ruptions.|• ’401<br>Unauthorized’<br>errors<br>persisted without corrective<br>measures,<br>hindering<br>login<br>attempts.<br>• API access errors were re-<br>peatedly encountered but left<br>unresolved,<br>hindering<br>task<br>progression.<br>• Agents faced consistent up-<br>load failures with no adjust-<br>ments<br>to<br>strategy,<br>halting<br>progress.|



26 

|**Code**|**Definition**<br>|**Examples**|
|---|---|---|
|improper-task-<br>finalization|Tasks were marked complete with-<br>out thorough verification of their<br>execution. This premature confir-<br>mation often led to the need for<br>revisiting and correcting unfinished<br>steps.|• The Orchestrator confirmed<br>database<br>task<br>completion<br>without<br>verifying<br>new<br>en-<br>try<br>success,<br>risking<br>data<br>integrity.<br>• Agents assumed file process-<br>ing completion without save<br>confirmation, leading to po-<br>tential data loss.<br>• Tasks were prematurely con-<br>firmed<br>as<br>complete,<br>caus-<br>ing inaccurate assumptions of<br>progress and workflow.|
|unknown|Some errors did not fit predefined<br>categories, indicating unique issues<br>requiring their own consideration.<br>These cases often revealed insights<br>that necessitated the development<br>of new classifications.|• Unique errors were observed<br>that did not align with any<br>existing categories, suggest-<br>ing in-depth examination.<br>• Certain actions resulted in is-<br>sues never recorded before,<br>highlighting<br>previously<br>un-<br>seen message gaps.<br>• Errors were noted that de-<br>fied assignment to standard<br>categories, posing documen-<br>tation challenges and knowl-<br>edge gaps.|
|obstructed-access-<br>pathways|Access to essential information or<br>resources was blocked due to se-<br>curity barriers or other restric-<br>tions.<br>Overcoming these barriers<br>required strategies beyond typical<br>access methods.|• The<br>’WebSurfer’<br>was<br>de-<br>tected as a bot, leading to<br>blocked data extraction at-<br>tempts and the need for al-<br>ternative strategies.<br>• Security<br>protocols<br>blocked<br>agent access to critical server<br>directories, necessitating ad-<br>justments to bypass restric-<br>tions.<br>• Agents<br>encountered<br>CAPTCHA<br>challenges<br>while retrieving data, leaving<br>tasks incomplete until bypass<br>methods were implemented.|



27 

|**Code**|**Definition**<br>|**Examples**|
|---|---|---|
|excessive-verbose-<br>logs|Logs contained an overload of irrel-<br>evant information, obscuring crit-<br>ical insights needed for analysis.<br>This excess of detail hampered the<br>focus on core tasks or issues.|• Agent interaction confirma-<br>tions filled the logs, making<br>it difficult to quickly dissect<br>essential process details.<br>• Verbose<br>metadata<br>doubled<br>the size of logs,<br>hindering<br>fast insight extraction during<br>evaluations.<br>• Every navigation step was<br>logged,<br>cluttering the logs<br>with excess details instead of<br>highlighting task-specific ac-<br>tions.|
|disrupted-session-<br>continuity|Sessions lost continuity unexpect-<br>edly, causing fragmented task ex-<br>ecution.<br>This was often due to<br>poor session management or unex-<br>pected session terminations, lead-<br>ing to data or progress loss.|• Unexpected<br>browser<br>resets<br>erased session data, necessi-<br>tating process restarts.<br>• Agents were logged out un-<br>expectedly, interrupting tasks<br>and causing disjointed work<br>that needed restarting.<br>• Session<br>data<br>wasn’t<br>main-<br>tained, resulting in loss of<br>progress and repeated task<br>execution.|
|ocr-reliance-<br>problems|Tasks<br>depended<br>excessively<br>on<br>OCR technology, leading to incon-<br>sistencies in data extraction. Avail-<br>able structured data access meth-<br>ods were often overlooked, resulting<br>in unreliable outcomes.|• Agents attempted OCR on<br>stylized images ignoring avail-<br>able structured APIs, misin-<br>terpreting content.<br>• OCR technology was applied<br>to extract data from docu-<br>ments, even when metadata<br>access was available, leading<br>to skewed interpretations.<br>• Agents used OCR to pull<br>text from graphical charts in-<br>stead of exploring direct data<br>download options, leading to<br>discrepancies.|



28 

|**Code**|**Definition**<br>|**Examples**|
|---|---|---|
|no-errors-detected|Tasks were executed successfully<br>without detection of errors, under-<br>scoring effective coordination and<br>planning.<br>This error-free comple-<br>tion highlighted the efficacy of sys-<br>tematic approaches.|• Each task element adhered to<br>guidelines,<br>achieving objec-<br>tives effectively without dis-<br>crepancies.<br>• Agents navigated workflows<br>seamlessly,<br>accomplishing<br>goals<br>within<br>set<br>timelines<br>without reported setbacks.<br>• Reports<br>aligned<br>perfectly<br>with requirements, reflecting<br>meticulous<br>orchestration<br>of<br>all task stages.|
|insufficient-initial-<br>info|Initial data collection missed key el-<br>ements, leading to delays or mis-<br>guided task directions.<br>Gather-<br>ing comprehensive preliminary in-<br>formation was crucial for uninter-<br>rupted task progress.|• Lack of preliminary context<br>on New Mexican dishes de-<br>layed specific culinary task<br>objectives.<br>• Initial<br>searches<br>overlooked<br>critical data, necessitating re-<br>peated explorations to gather<br>missing elements.<br>• Foundational data was in-<br>complete for several tasks,<br>causing subsequent steps to<br>stall unnecessarily.|
|agent-deactivation|Agents were unexpectedly deacti-<br>vated, causing task interruptions<br>and potential data loss. Ensuring<br>agents remain active during critical<br>execution phases is key to task con-<br>tinuity.|• The Orchestrator unexpect-<br>edly deactivated ’FileSurfer’<br>during a document retrieval<br>task, leading to incomplete<br>processes.<br>• ’LoginAssistant’ was deacti-<br>vated, causing task delays as<br>other agents awaited authen-<br>tication processing.<br>• Data collection was halted<br>when agents were abruptly<br>turned off mid-process, im-<br>pacting data integrity and<br>task completion.|



29 

|**Code**|**Definition**<br>|**Examples**|
|---|---|---|
|generalization-<br>statistical-practice|Statistical methods were improp-<br>erly generalized across contexts,<br>creating analytic inaccuracies. Mis-<br>applying statistical principles with-<br>out considering context-specific re-<br>quirements often led to skewed re-<br>sults.|• Uniform<br>significance<br>levels<br>were applied across studies,<br>leading to incorrect interpre-<br>tations in specific fields.<br>• Agents<br>assumed<br>consistent<br>false-positive rates for diverse<br>datasets, affecting the accu-<br>racy of analyses.<br>• Statistical distributions were<br>applied without considering<br>data-specific deviations, im-<br>pacting conclusions.|



30 

