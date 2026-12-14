<!-- Convertido desde: Large Language Model Based Multi-agents A Survey of Progress and Challenges.pdf (10 páginas) -->

Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence (IJCAI-24) Survey Track 

**Large Language Model based Multi-Agents: A Survey of Progress and Challenges Taicheng Guo**<sup>1</sup> , **Xiuying Chen**<sup>2</sup> , **Yaqi Wang**<sup>3</sup><sup>_∗_</sup> , **Ruidi Chang**<sup>4</sup> , **Shichao Pei**<sup>5</sup> , **Nitesh V. Chawla**<sup>1</sup> , **Olaf Wiest**<sup>1</sup> , **Xiangliang Zhang**<sup>1</sup> 

1University of Notre Dame 

2King Abdullah University of Science and Technology 

3Southern University of Science and Technology 

4Independent Researcher 

5University of Massachusetts Boston 

_{_ tguo2, ywang84, nchawla, owiest, xzhang33 _}_ @nd.edu, xiuying.chen@kaust.edu.sa, ruidic@alumni.cmu.edu, shichao.pei@umb.edu 

# **Abstract** 

Large Language Models (LLMs) have achieved remarkable success across a wide array of tasks. Due to their notable capabilities in planning and reasoning, LLMs have been utilized as autonomous agents for the automatic execution of various tasks. Recently, LLM-based agent systems have rapidly evolved from single-agent planning or decision-making to operating as multi-agent systems, enhancing their ability in complex problem-solving and world simulation. To offer an overview of this dynamic field, we present this survey to offer an in-depth discussion on the essential aspects and challenges of LLM-based multi-agent (LLM-MA) systems. Our objective is to provide readers with an in-depth understanding of these key points: the domains and settings where LLM-MA systems operate or simulate; the profiling and communication methods of these agents; and the means by which these agents develop their skills. For those interested in delving into this field, we also summarize the commonly used datasets or benchmarks. To keep researchers updated on the latest studies, we maintain an open-source GitHub repository (github.com/taichengguo/LLM ~~M~~ ultiAgents ~~S~~ urve y ~~P~~ apers), dedicated to outlining the research of LLM-MA research. 

# **1 Introduction** 

Large Language Models (LLMs) have recently shown remarkable potential in reaching a level of reasoning and planning capabilities comparable to humans. Hence, LLM-based agent has been studied and rapidly developed to understand and generate human-like instructions, facilitating sophisticated interactions and decision-making in a wide range of contexts [Yao _et al._ , 2023; Shinn _et al._ , 2023; Li _et al._ , 

> _∗_ This work was done when Yaqi was a visiting student at the University of Notre Dame. 

2023d]. Timely survey papers have systematically summarized the progress of LLM-based agents [Xi _et al._ , 2023; Wang _et al._ , 2023b]. Recently, agent systems based on LLMs have rapidly evolved from using a single planning or decision-making agent to collaborating as multi-agent systems. Compared to systems using a single LLM-powered agent, LLM-based Multi-Agents (LLM-MA) offer advanced capabilities by 1) specializing LLMs into various distinct agents, each with different capabilities, and 2) enabling interactions among these diverse agents to simulate complex real-world environments effectively. In this context, multiple autonomous agents collaboratively engage in planning, discussions, and decision-making, mirroring the cooperative nature of human group work in problem-solving tasks. This approach capitalizes on the communicative capabilities of LLMs, leveraging their ability to generate text for communication and respond to textual inputs. Furthermore, it exploits LLMs’ extensive knowledge and their latent potential to specialize in specific tasks. Recent research has demonstrated promising results in utilizing LLM-MA for solving various tasks, such as software development [Hong _et al._ , 2023; Qian _et al._ , 2023], multi-robot systems [Mandi _et al._ , 2023; Zhang _et al._ , 2023c], society simulation [Park _et al._ , 2023; Park _et al._ , 2022]. Due to its interdisciplinary nature, this field has attracted a diverse range of researchers, expanding beyond AI experts to include those from social science, psychology, and policy research. The volume of research papers is rapidly increasing [Gao _et al._ , 2023b], as shown in Fig. 1, thus broadening the impact of LLM-MA research. Nonetheless, earlier efforts were undertaken independently, resulting in an absence of a systematic review to summarize them, establish comprehensive blueprint of this field, and examine future research challenges. This underscores the significance of our work and serves as the motivation behind presenting this survey paper, dedicated to the research on LLM-MA. Readers of this survey will gain a comprehensive overview of LLMMA systems, including fundamental concepts, the latest research trends and applications. We recognize this field is in its early stages and is rapidly evolving with fresh methodologies and applications. We hope our survey will inspire further innovations in this field, as well as applications across a wide 

8048 

Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence (IJCAI-24) Survey Track 



Figure 1: The rising trend of LLM-MA study. The work in _Problem Solving_ and _World Simulation_ is categorized by topics and papers within each category are counted every 3-month, as shown on leaves. 

### array of research disciplines. 

To assist individuals from various backgrounds in understanding LLM-MA techniques and to complement existing surveys by tackling unresolved questions, we have organized our survey paper in the following manner. After laying out the background knowledge in Section 2, we address a pivotal question: _How are LLM-MA systems aligned with the collaborative task-solving environment_ ? To answer this, we present a comprehensive schema for positioning, differentiating, and connecting various aspects of LLM-MA systems in **Section 3** . We delve into this question by discussing: 1) the **agents-environment interface** , which details how agents interact with the task environment; 2) **agent profiling** , which explains how an agent is characterized by an LLM to behave in specific ways; 3) **agent communication** , which examines how agents exchange messages and collaborate; and 4) **agent capability acquisition** , which explores how agents develop their abilities to effectively solve problems. An additional perspective for reviewing studies about LLM-MA is their application. In **Section 4** , we categorize current **applications** into two primary streams: multi-agents for **problem-solving** and multi-agents for **world simulation** . To guide individuals in identifying appropriate **tools and resources** , we present open-source implementation frameworks for studying LLMMA, as well as the usable datasets and benchmarks in **Section 5** . Based on the previous summary, we open the dis- 

cussion for future research challenges and opportunities in Section 6. The conclusions are summarized in Section 7. 

# **2 Background** 

## **2.1 Single-Agent Systems Powered LLMs** 

We introduce the background by first outlining the capabilities of a single-agent system based on LLMs, following the discussion presented in [Weng, 2023]. 

**Decision-making Thought:** This term denotes the capability of LLM-based agent, guided by prompts, to break down complex tasks into smaller goals [Khot _et al._ , 2022], think through each part methodically (sometimes exploring multiple paths) [Yao _et al._ , 2023], or learn from feedback [Shinn _et al._ , 2023] to perform better decision-making on complex tasks. This capability enhances the autonomy of LLM-based agent and bolsters its effectiveness in problem-solving. 

**Tool-use:** LLM-based agents’ tool-use capability allows them to leverage external tools and resources to accomplish tasks, enhancing their functional capabilities and operate more effectively in diverse and dynamic environments [Li _et al._ , 2023d; Ruan _et al._ , 2023; Gao _et al._ , 2023b]. 

**Memory:** This ability refers to the capability of LLMbased agent for conducting in-context learning [Dong _et al._ , 2022] as short memory or external vector database [Lewis _et_ 

8049 

Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence (IJCAI-24) Survey Track 

_al._ , 2020] as long memory to preserve and retrieve information over prolonged periods [Wang _et al._ , 2023b]. This ability enables a single LLM-based agent to maintain contextual coherence and enhance learning from interactions. 

## **2.2 Single-Agent VS. Multi-Agent Systems** 

Single-Agent systems empowered by LLMs have shown inspiring cognitive abilities [Sumers _et al._ , 2023]. The construction of such systems concentrates on formulating their internal mechanisms and interactions with the external environment. Conversely, LLM-MA systems emphasize diverse agent profiles, inter-agent interactions, and collective decision-making processes. From this perspective, more dynamic and complex tasks can be tackled by the collaboration of multiple autonomous agents, each of which is equipped with unique strategies and behaviors, and engaged in communication with one another. 

# **3 Dissecting LLM-MA Systems** 

In this section, we delve into the intricacies of LLM-MA systems, where multiple autonomous agents engage in collaborative activities akin to human group dynamics in problemsolving scenarios. A critical inquiry we address is how these LLM-MA systems are aligned to their operational environments and the collective objectives they are designed to achieve. To shed light on this, we present the general architecture of these systems in Fig. 2(a). Our analysis dissects the operational framework of these systems, focusing on four key aspects: the agents-environment interface, agent profiling, agent communication, and agent capability acquisition. 

## **3.1 Agents-Environment Interface** 

The operational environments defines the specific contexts or settings in which the LLM-MA systems are deployed and interact. Examples of these environments include software development [Hong _et al._ , 2023], gaming [Mao _et al._ , 2023], social behavior modeling [Park _et al._ , 2023]. The LLM-based agents perceive and act within the environment, which in turn influences their behavior and decision making. For example, in the Werewolf Game simulation, the environment sets the game’s framework, including discussion periods, voting mechanics, reward rules, etc. Agents, such as werewolves and the Seer, perform specific actions like killing or checking roles. Then agents receive feedback from the game setting, which guides agents in adjusting their strategies. Referring to the way in which agents interact with the environment as the _Agents-Environment Interface_ , we categorize the existing interfaces into three types, _Sandbox, Physcial_ , and _None_ , as detailed in Table 1. The **_Sandbox_** refers to a simulated or virtual environment built by human where agents can interact more freely and experiment with various actions and strategies. This kind of interface is widely used in software development (code interpreter as simulated environment) [Hong _et al._ , 2023], and gaming (game rules as simulated environment) [Mao _et al._ , 2023]. The **_Physical_** is a real-world environment where agents interact with physical entities and obey real-world physics and constraints. In physical space, agents normally need to take actions that can have direct physical 

outcomes. For example, in tasks such as making sandwiches and packing groceries, robotic agents are required to perform actions iteratively, observe the physical environment, and continuously refine their actions [Mandi _et al._ , 2023]. Lastly, **_None_** refers to scenarios where there is no specific external environment, and agents do not interact with any environment. For example, many applications [Du _et al._ , 2023; Xiong _et al._ , 2023] utilize multiple agents to debate a question to reach a consensus. These applications primarily focus on agents communication and do not rely on the environment. 

## **3.2 Agents Profiling** 

In LLM-MA systems, agents generally assume distinct roles, each with comprehensive descriptions encompassing characteristics, capabilities, and constraints. For instance, in software development, agents could take on the roles of product managers and engineers, each with responsibilities and expertise that guide the development process. Similarly, in a debating platform, agents might be designated as proponents, opponents, or judges, each with unique strategies to fulfill their roles effectively. These profiles are crucial for defining the agents’ interactions within their respective environments. Table 1 lists the agent **_Profiles_** in recent LLM-MA works. Regarding the **_Agent Profiling Methods_** , we categorized them into three types: _Pre-defined, Model-Generated_ , and _Data-Derived_ . In the **_Pre-defined_** cases, agent profiles are explicitly defined by the system designers. The **_ModelGenerated_** method creates agent profiles by models, e.g., large language models. The **_Data-Derived_** method involves constructing agent profiles based on pre-existing datasets. 

## **3.3 Agents Communication** 

The communication between agents in LLM-MA systems is the critical infrastructure supporting collective intelligence. We dissect agent communication from: 1) _Communication Paradigms_ : the styles and methods of interaction between agents; 2) _Communication Structure_ : the organization of communication networks within the multi-agent system; and 3) _Communication Content_ exchanged between agents. 

**Communication Paradigms:** Current LLM-MA systems mainly take three paradigms for communication: _Cooperative_ , _Debate_ , and _Competitive_ . **_Cooperative_** agents work together towards a shared goal or objectives, typically exchanging information to enhance a collective solution. The **_Debate_** paradigm is employed when agents engage in argumentative interactions, presenting and defending their own viewpoints or solutions, and critiquing those of others. This paradigm is ideal for reaching a consensus or a more refined solution. **_Competitive_** agents work towards their own goals that might be in conflict with the goals of other agents. 

**Communication Structure:** Fig. 2(b) shows four typical communication structures in LLM-MA systems. **_Layered_** is structured hierarchically, with agents at each level having distinct roles and primarily interacting within adjacent layers. [Liu _et al._ , 2023] introduces a framework called Dynamic LLM-Agent Network, which organizes agents in a multi-layered feed-forward network. **_Decentralized_** operates 

8050 

Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence (IJCAI-24) Survey Track 



Figure 2: (a) The Architecture of LLM-MA Systems. (b) The Agent Communication Structure. 

on a peer-to-peer network, where agents directly communicate with each other. **_Centralized_** involves a central agent coordinating the system’s communication, with other agents primarily interacting through this central node. **_Shared Message Pool_** is proposed by MetaGPT [Hong _et al._ , 2023] which maintains a shared message pool where agents publish messages and subscribe to relevant messages based on their profiles, thereby boosting communication efficiency. 

**Communication Content:** In LLM-MA systems, the communication content typically takes the form of text. The specific content varies widely and depends on the particular application. For example, in software development, agents may communicate with each other about code segments. In simulations of games like Werewolf, agents might discuss their analyses, suspicions, or strategies. 

## **3.4 Agents Capabilities Acquisition** 

LLM-MA systems enable agents to learn and evolve dynamically for developing their skills. In this context, there are two fundamental concepts: the types of **_feedback_** from which agents should learn to enhance their capabilities, and the **_strategies_** for agents to **_adjust_** themselves to effectively solve complex problems. 

**Feedback:** Feedback involves the critical information that agents receive about the outcome of their actions, helping the agents learn the potential impact of their actions and adapt to complex and dynamic problems. In most studies, the format of feedback provided to agents is textual. Based on the sources from which agents receive this feedback, it can be categorized into four types. **1) Feedback from Environment** , e.g., from either real world environments or virtual environments [Wang _et al._ , 2023b]. It is prevalent in most LLM-MA for problem-solving scenarios, including software development (agents obtain feedback from code interpreter), and embodied multi-agents systems (robots obtain feedback from real-world or simulated environments). **2) Feedback from Agents Interactions** means that the feedback comes 

from the judgement of other agents or from agents communications. It is common in scenarios like science debates where agents learn to critically evaluate and refine the conclusions through communications, as well as in game simulation where agents learn to refine strategies through previous interactions between other agents. **3) Human Feedback** comes directly from humans and is crucial for aligning the multi-agent system with human preferences. This kind of feedback is widely used in most “Human-in-the-loop” applications [Wang _et al._ , 2021]. **4) None** . There are cases with no feedback for the agents. This often happens in world simulation. In such scenarios, like propagation simulation, the emphasis is on result analysis, and hence, feedback is not a component of the system. 

**Agents Adjustment to Complex Problems:** To enhance their capabilities, agents in LLM-MA systems can adapt through three main solutions. **1) Memory Retrieval.** Most LLM-MA systems leverage a memory module for agents to adjust their behavior. Agents store information from previous interactions and feedback in their memory. When performing actions, they can retrieve relevant, valuable memories, particularly those containing successful actions for similar past goals, as highlighted in [Wang _et al._ , 2023b]. **2) Self-Evolution.** Instead of only relying on the historical records to decide subsequent actions as seen in _Memory_ - based solutions, agents can dynamically self-evolve by modifying themselves, e.g., altering their initial goals and planning strategies, and training themselves based on feedback or communication logs. [Nascimento _et al._ , 2023] proposes a self-control loop process to allow each agent in the multiagent systems to be self-managed and self-adaptive to dynamic environments, thereby improving the cooperation efficiency of multiple agents. [Zhang _et al._ , 2023b] introduces ProAgent which anticipates teammates’ decisions and dynamically adjusts each agent’s strategies based on the communication logs between agents, facilitating mutual understanding and improving collaborative planning capa- 

8051 

Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence (IJCAI-24) Survey Track 

bility. [Wang _et al._ , 2023a] discusses a _Learning through Communication_ (LTC) paradigm, using the communication logs of multi-agents to generate datasets to train or fine-tune LLMs. LTC enables continuous adaptation and improvement of agents through interaction with their environments and other agents, breaking the limits of in-context learning or supervised fine-tuning, which don’t fully utilize the feedback received during interactions with the environment and external tools for continuous training. **3) Dynamic Generation.** In some scenarios, the system can generate new agents on-the-fly during its operation [Chen _et al._ , 2023a; Chen _et al._ , 2023c]. This capability enables the system to scale and adapt effectively, as it can introduce agents that are specifically designed to address current needs and challenges. 

With the scaling up LLM-MA involving a larger number of agents, the escalating complexity of managing agents has been a critical problem. _Agents Orchestration_ emerged as a pivotal challenge [Moura, 2023; Dibia, 2023]. We will further discuss this topic in Section 6.4. 

# **4 Applications** 

We summarize two kinds of applications in Table 1: **Problem Solving** and **World Simulation** as discussed below. 

## **4.1 LLM-MA for Problem Solving** 

The main motivation of using LLM-MA for problem solving is to harness the collective capabilities of agents with specialized expertise. These agents, each acting as individuals, collaborate to address complex problems effectively. 

**Software Development** Given that software development is a complex endeavor requiring the collaboration of various roles like product managers, programmers, and testers, LLMMA systems are typically set to emulate these distinct roles and collaborate to address the intricate challenge. Following the workflow of software development, the communication structure among agents is usually layered. Agents generally interact with the code interpreter, other agents, or human to iteratively refine the generated code. Recent LLM-MA work for software development includes the Role-play [Li _et al._ , 2023b; Dong _et al._ , 2023], Workflow Procedures such as Standardized Operating Procedures (SOPs) [Hong _et al._ , 2023], Waterfall Model [Qian _et al._ , 2023], effective test case generation, execution, and optimization [Huang _et al._ , 2023a]. 

**Embodied Agents** Most embodied agents applications inherently utilize multiple robots working together to perform complex real-world planning and manipulation tasks with heterogeneous robot capabilities. Hence, LLM-MA can be used to empower robots with different capabilities, especially planning and communication capabilities, and cooperate to solve real-world physical tasks, such as navigation [Yu _et al._ , 2023; Zhang _et al._ , 2023c], food making, grocery packing, and cabinet arrangement [Mandi _et al._ , 2023]. Furthermore, some work aims to improve the efficiency of robots’ cooperation including evaluating the effectiveness of communication structures [Chen _et al._ , 2023d], and building robots’ consensus-seeking with negotiation framework [Chen _et al._ , 2023b]. 

**Science Experiments** Multiple agents who play as different specialists can also be used to form a science team for science experiments. Unlike previous methods, this scenario emphasizes human oversight due to the high expenses of science experiments and the hallucination of LLM agents. Human experts are at the center of these agents to process information of agents and give feedback to the agents. [Zheng _et al._ , 2023] utilizes multiple agents, each focusing on specific tasks including strategy planning, literature search, robotic operations, etc. All these agents interact with humans to work collaboratively to optimize the synthesis process of complex materials. 

**Science Debate** LLM-MA can be set for science debating scenarios, where agents debate with each other to enhance the collective reasoning capabilities in tasks such as massive multitask language understanding [Hendrycks _et al._ , 2020], StrategyQA [Geva _et al._ , 2021], medical diagnosis [Tang _et al._ , 2023]. The main idea is that each agent initially offers its analysis of a problem, which is then followed by a joint debating process. Through multiple rounds of debate, the agents converge on a consensus answer. Through debating, the reasoning factuality [Du _et al._ , 2023] and inter-consistency between different LLMs [Xiong _et al._ , 2023] can be improved. 

## **4.2 LLM-MA for World Simulation** 

Another mainstream application of LLM-MA is world simulation, which spans a diverse range of fields including social sciences, gaming, etc. The key reason for employing LLMMA in world simulations lies in their exceptional role-playing abilities, which are crucial for realistically depicting various viewpoints. The environment of world simulation is usually crafted to reflect the specific scenario being simulated, with agents designed in various profiles to match this context. Unlike problem-solving which focuses on agent cooperation, world simulation systems involve diverse methods of agent management and communication, reflecting the complexity and variety of real-world interactions. Next, we explore simulations conducted in diverse fields. 

**Societal Simulation** In societal simulation, LLM-MA models are used to simulate social behaviors, aiming to explore the potential social dynamics and propagation, test social science theories, and populate virtual spaces and communities with realistic social phenomena [Park _et al._ , 2023]. Leveraging LLM’s capabilities, agents with unique profiles engage in extensive communication, generating rich behavioral data for in-depth social science analysis. The scale of societal simulation has expanded over time, beginning with smaller [Park _et al._ , 2023], more intimate settings, and larger [Park _et al._ , 2022], more intricate ones [Gao _et al._ , 2023a]. Beyond simulation, recent studies [Chen _et al._ , 2023b; Kaiya _et al._ , 2023; Li _et al._ , 2023a; Li _et al._ , 2023f; Ziems _et al._ , 2023] highlight the evolving complexity in multi-agent systems, LLM impacts on social networks, and their integration into social science research. 

**Gaming** LLM-MA is well-suited for creating gaming environments since it enables the development of controlled, scalable, and dynamic settings that closely mimic human interactions, making it ideal for testing game theory hypotheses like 

8052 

Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence (IJCAI-24) Survey Track 

|||||**Agents-Env.**<br>**Itf**|**Agents Pi**|**rofiling**|**Co**|**Agents**<br>**mmunication**|**Agents Capabili**|**ties Acquisition**|
|---|---|---|---|---|---|---|---|---|---|---|
|**Motivation**|**Research**|**Domain & Goals**|**Work**|**nerace**|**Profiling**<br>**methods**|**Profiles**<br>**(examples)**|**Paradigms**|**Structure**|**Feedback from**|**Agents**<br>**Adjustment**|
||||[Qian_et al._, 2023]|Sandbox|Pre-defined,<br>Model-Generated|CTO,<br>programmer|Cooperative|Layered|Environment,<br>Agent interaction,<br>Human<br>|Memory,<br>Self-Evolution|
||Softwa|re development|[Hong_et al._, 2023]|Sandbox|Pre-defined|Product Manager,<br>Engineer|Cooperative|Layered,<br>Shared Message Pool|Environment,<br>Agent interaction,<br>Human|Memory,<br>Self-Evolution|
||||[Dong_et al._, 2023]|Sandbox<br>|Pre-defined,<br>Model-Generated|Analyst,<br>coder|Cooperative|Layered<br>|Environment,<br>Agent interaction<br>|Memory,<br>Self-Evolution|
|||Multi-robot<br>planning|[Chen_et al._, 2023d]|Sandbox,<br>Physical|Pre-defined|Robots|Cooperative|Centralized,<br>Decentralized|Environment,<br>Agent interaction|Memory|
||Embodied<br>Agents|Multi-robot<br>collaboration<br>|[Mandi_et al._, 2023]|Sandbox,<br>Physical|Pre-defined|Robots|Cooperative|Decentralized|Environment,<br>Agent interaction<br>|Memory|
|Problem<br>Solving||Multi-Agents<br>cooperation|[Zhang_et al._, 2023c]|Sandbox|Pre-defined|Robots<br>|Cooperative|Decentralized|Environment,<br>Agent interaction|Memory|
||Science<br>Experiments|Optimization<br>of MOF|[Zheng_et al._, 2023]|Physical|Pre-defined|Strategy planers,<br>literature<br>collector,coder|Cooperative|Centralized|Environment,<br>Human|Memory|
|||Improving<br>Factuality|[Du_et al._, 2023]|None|Pre-defined|Agents|Debate|Decentralized|Agent interaction|Memory|
||Science<br>Debate|Examining,<br>Inter-Consistency|[Xiong_et al._, 2023]|None|Pre-defined|Proponent,<br>Opponent,<br>Judge|Debate|Centralized,<br>Decentralized|Agent interaction|Memory|
|||Evaluators<br>for debates|[Chan_et al._, 2023]|None|Pre-defined|Agents|Debate|Centralized,<br>Decentralized|Agent interaction|Memory|
|||Multi-Agents<br>for Medication|[Tang_et al._, 2023]|None|Pre-defined|Cardiology,<br>Surgery|Debate,<br>Cooperative|Centralized,<br>Decentralized|Agent interaction|Memory|
|||Modest Community<br>(25persons)|[Park_et al._, 2023]|Sandbox|Model-generated|Pharmacy,<br>shopkeeper|-|-|Environment,<br>Agent interaction|Memory|
|||Online community<br>(1000persons)|[Park_et al._, 2022]|None|Pre-defined,<br>Model-generated<br>i|Camping,<br>fishing<br>|-|-|Agent interaction|Dynamic<br>Generation|
||Society|Emotion propagation|[Gao_et al._, 2023a]|None|Pre-defined,<br>Model-generated|Real-world<br>user|-|-|Agent interaction|Memory|
|||Real-time<br>social interactions|[Kaiya_et al._, 2023]|Sandbox|Pre-defined|Real-world<br>user|-|-|Environment,<br>Agent interaction|Memory|
|||Opinion dynamics|[Li_et al._, 2023a]|None|Pre-defined|NIN, NINL,<br>NIL|-|-|Agent interaction|Memory|
|World<br>Simulation||WereWolf|[Xu_et al._, 2023b]<br>[Xu_et al._, 2023c]|Sandbox|Pre-defined|Seer,<br>werewolf,<br>villager<br>|Cooperative,<br>Debate,<br>Competitive<br>|Decentralized|Environment,<br>Agent interaction|Memory|
||Gaming|Avalon|[Light_et al._, 2023b]<br>[Wang_et al._, 2023c]|Sandbox|Pre-defined|Servant,<br>Merlin,<br>Assassin|Cooperative,<br>Debate,<br>Competitive|Decentralized|Environment,<br>Agent interaction|Memory|
|||Welfare Diplomacy|[Mukobi_et al._, 2023]|Sandbox|Pre-defined|Countries|Cooperative,<br>Competitive|Decentralized|Environment,<br>Agent interaction|Memory|
|||Human behavior<br>Simulation|[Aher_et al._, 2023]|Sandbox|Pre-defined|Humans|-|-|Agent interaction|Memory|
||Psychology|Collaboration<br>Exploring<br>|[Zhang_et al._, 2023d]|None|Pre-defined<br>|Agents|Cooperative,<br>Debate|Decentralized|Agent interaction|Memory|
|||Macroeconomic<br>simulation|[Li_et al._, 2023e]|None|Pre-defined,<br>Model-generated|Labor|Cooperative|Decentralized|Agent interaction|Memory|
||Economy|Information<br>Marketplaces|[Weiss_et al._, 2024]|Sandbox|Pre-defined,<br>Data-Derived|Buyer|Cooperative,<br>Competitive|Decentralized|Environment,<br>Agent interaction|Memory|
|||Improving<br>financial trading|[Li_et al._, 2023g]|Physical|Pre-defined|Trader|Debate|Decentralized|Environment,<br>Agent interaction|Memory|
|||i<br>Economic theories|[Zhao_et al._, 2023]|Sandbox|Pre-defined,<br>Model-Generated|Restaurant,<br>Customer|Competitive|Decentralized|Environment,<br>Agent interaction|Memory,<br>Self-Evolution|
||Recommender<br>|Simulating<br>user behaviors|[Zhang_et al._, 2023a]|Sandbox|Data-Derived|Users from<br>MovieLens-1M|-|-|Environment|Memory|
||Systems|<br>Simulating user-item<br>interactions|[Zhang_et al._, 2023e]|Sandbox|Pre-defined,<br>Data-Derived|User Agents<br>Item Agents|Cooperative|Decentralized|Environment,<br>Agent interaction|Memory|
||Policy|Public<br>Administration|[Xiao_et al._, 2023]|None|Pre-defined|Residents|Cooperative|Decentralized|Agent interaction|Memory|
||Making|War Simulation<br>|[Hua_et al._, 2023]|None|Pre-defined<br>i|Countries<br>|Competitive|Decentralized|Agent interaction<br>|Memory|
||Disease|Human Behaviors<br>to epidemics|[Ghaffarzadegan<br>_et al._, 2023]|Sandbox|Pre-defined,<br>Model-Generated|Conformity<br>traits|Cooperative|Decentralized|Environment,<br>Agent interaction|Memory<br>|
|||Public health|[Williams<br>_et al._, 2023]|Sandbox|Pre-defined,<br>Model-Generated|Adults aged<br>18 to 64|Cooperative|Decentralized|Environment,<br>Agent interaction|Memory,<br>Dynamic<br>Generation|



Table 1: Summary of the LLM-MA studies. We categorize current work according to their motivation, research domains and goals, and detail each work from different aspects regarding _Agents-Environment Interface_ , _Agents Profiling_ , _Agents Communication_ and _Agents Capability Acquisition_ . “-” denotes that a particular element is not specifically mentioned in this work. 

persuasion, leadership, and so on [Xu _et al._ , 2023b]. Most game simulations rely on language communication, offering a sandbox environment within game settings. Currently, some work focuses on designing new decision-making models by simulating strategy games such as Avalon [Wang _et al._ , 2023c] and Werewolf [Xu _et al._ , 2023c]. Some work emphasizes exploring the agents’ Theory of Mind [Li _et al._ , 2023c; Fan _et al._ , 2023] or psychology theories by simulating psychological games like the iterated Prisoner’s Dilemma [Akata _et al._ , 2023]. Furthermore, some work [Xu _et al._ , 2023b; 

Mao _et al._ , 2023; Light _et al._ , 2023a; Mukobi _et al._ , 2023] focuses on building a comprehensive game simulation framework for further developing advanced simulation. 

**Psychology** In psychology, one approach that aligns with societal simulations involves using multiple agents to simulate humans with various traits. Psychological theories are then applied to analyze the emergent behavioral patterns, providing insights into how individual psychological traits influence collective actions. Another approach involves directly applying psychological experiments to these agents, and an- 

8053 

Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence (IJCAI-24) Survey Track 

alyzing their behaviors statistically. Each agent operates independently, without interacting with others. Through psychology simulation, current work focuses on understanding how agents with different traits can acquire, demonstrate, and evolve social skills such as joint attention, communication, and cultural or knowledge learning [Kovaˇc _et al._ , 2023; Zhang _et al._ , 2023d; Aher _et al._ , 2023]. 

|**Motivation**|**Domain**|**Datasets and Benchmarks**|**Used by**|**Links**|
|---|---|---|---|---|
||Software<br>Development|HumanEval<br>MBPP<br>SoftwareDev|[Hong_et al._, 2023]<br>[Hong_et al._, 2023]<br>[Hong_et al._,2023]<br>|Link<br>Link<br>Link|
|Problem<br>Solving|Embodied AI|RoCoBench<br>Watch-And-Help<br>ThreeDWorld Transport<br>HM3D v0.2|[Mandi_et al._, 2023]<br>[Zhang_et al._, 2023c]<br>[Zhang_et al._, 2023c]<br>[Yu_et al._,2023]<br>|Link<br>Link<br>Link<br>Link<br>|
|||MMLU|[Tang_et al._, 2023]|Link|
|||MedQA|[Tang_et al._, 2023]<br>|Link|
||Science|PubMedQA|[Tang_et al._, 2023]<br>|Link|
||Debate|GSM8K|[Du_et al._, 2023]|Link|
|||StrategyQA<br>Chess Move Validity|[Xiong_et al._, 2023]<br>[Du_et al._,2023]<br>|Link<br>Link|
||Society|SOTOPIA<br>Gender Discrimination<br>Nuclear Energy|[Zhou_et al._, 2023b]<br>[Gao_et al._, 2023a]<br>[Gao_et al._,2023a]<br>|/<br>/<br>/|
|||Werewolf<br>Avalon|[Xu_et al._, 2023b]<br>[Light_et al._, 2023a]<br>|/<br>/|
|World<br>Silti|Gaming|Welfare Diplomacy<br>Overcooked-AI Layout<br>Chameleon|[Mukobi_et al._, 2023]<br>[Agashe_et al._, 2023]<br>[Xu_et al._, 2023a]|/<br>/<br>Link|
|muaon||Undercover|[Xu_et al._,2023a]|Link|
|||Ultimatum Game TE|[Aher_et al._, 2023]|Link|
||Psychology|Garden Path TE<br>Wisdom of Crowds TE|[Aher_et al._, 2023]<br>[Aher_et al._,2023]<br>|Link<br>Link|
||Recommender<br>Systems|MovieLens-1M<br>Amazon review dataset|[Zhang_et al._, 2023a]<br>[Zhang_et al._,2023e]<br>|Link<br>/|
||PolicyMaking|BoardConnectivity|[Hua_et al._,2023]|Link|



Table 2: Datasets and Benchmarks commonly used in LLM-MA studies. “ / ” denotes the unavailability of data link. 

**Economy** LLM-MA is used to simulate economic and financial trading environments mainly because it can serve as implicit computational models of humans. In these simulations, agents are provided with endowments, information, or set with pre-defined preferences, allowing for an exploration of their actions in financial contexts. This is similar to the way economists model “homo economicus”, the characterization of man in some economic theories as a rational person who pursues wealth [Horton, 2023]. Several studies have demonstrated the diverse applications of LLM-MA in simulating economic scenarios, encompassing macroeconomic activities [Li _et al._ , 2023e], information marketplaces [Weiss _et al._ , 2024], financial trading [Li _et al._ , 2023g], and virtual restaurant operation simulation [Zhao _et al._ , 2023]. 

**Recommender Systems** The use of LLM-MA in recommender systems is similar to that in psychology since studies in both fields involve the consideration of extrinsic and intrinsic human factors such as cognitive processes and personality [Lex and Schedl, 2022]. One way to use LLM-MA in recommender systems is to directly introduce items to multiple agents within diverse traits and conduct statistics of the preferences of different agents to explore insights into phenomena like the filter bubble effect [Zhang _et al._ , 2023a]. Another way is to treat both users and items as agents and the user-item communication as interactions, simulating the preference propagation to explore the collaborative filtering essence [Zhang _et al._ , 2023e]. 

**Policy Making** Similar to simulations in gaming and economic scenarios, policy making requires strong decision- 

making capabilities to realistic and dynamic complex problems. LLM-MA can be used to simulate the policy making via simulating the impact of various policies on different communities. These simulations provide valuable insights into how policies are formulated and their potential effects, aiding policymakers in understanding and anticipating the consequences of their decisions [Farmer and Axtell, 2022]. The research outlined in [Xiao _et al._ , 2023] is centered on simulating a township water pollution crisis and [Hua _et al._ , 2023] introduces WarAgent to simulate key historical conflicts. 

**Disease Propagation Simulation** Leveraging the societal simulation capabilities of LLM-MA can also be used to simulate disease propagation. Recent study [Williams _et al._ , 2023; Navid _et al._ , 2023] delves into the use of LLM-MA in simulating disease spread, showing how these agents can accurately emulate human decision-making processes to disease outbreaks. 

# **5 Implementation Tools and Resources 5.1 Multi-Agents Frameworks** 

MetaGPT [Hong _et al._ , 2023], CAMEL [Li _et al._ , 2023b], and Autogen [Wu _et al._ , 2023] are the three most popular open-source multi-agent frameworks. MetaGPT emphasizes embedding human workflow processes into the operation of language model agents and using an assembly line approach to assign specific roles to different agents. CAMEL focuses on the role-playing and “mind” exploration. It serves as a tool for generating conversational data that help to understand how communicative agents behave and interact. AutoGen focuses on the concept of “customizable and conversable agents”. It enables developers to define/program agents using both natural language and code, making it applicable from technical areas such as coding and mathematics to consumerfocused sectors like entertainment. More recently, [Chen _et al._ , 2023c; Chen _et al._ , 2023a] introduce frameworks for dynamic multi-agent collaboration, while [Zhou _et al._ , 2023a; Li _et al._ , 2023h; Xie _et al._ , 2023] present frameworks for emphasizing the agents’ adaptability in task-solving and social simulations. 

## **5.2 Datasets and Benchmarks** 

We summarize commonly used datasets or benchmarks for LLM-MA study in Table 2. For _Problem Solving_ , most datasets are used to evaluate the planning and reasoning capabilities by multiple agents’ cooperation or debate. In _World Simulation_ , datasets are used to evaluate the alignment between the simulated world and real-world or analyze the behaviors of different agents. However, in certain research applications like Science Team operations and economic modeling, there is still a need for comprehensive benchmarks. The development of such benchmarks would greatly benefit gauging the applicability of LLM-MA in complex and dynamic fields. 

# **6 Challenges and Opportunities** 

Studies of LLM-MA are advancing rapidly, giving rise to numerous challenges and opportunities. We identified several 

8054 

Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence (IJCAI-24) Survey Track 

critical challenges and potential areas for future study. 

## **6.1 Advancing into Multi-Modal Environment** 

Most LLM-MA research focused on text-based settings, excelling in processing and generating text. However, there is a notable lack in multi-modal settings, where agents need to handle and respond to various inputs like images, audio, and video. Integrating LLMs into multi-modal settings presents additional challenges in processing diverse data types and equipping agents to interpret and react beyond text. 

## **6.6 Applications and Beyond** 

LLM-MA systems can address complex issues and simulate real-world aspects. While current LLMs may have limits, technological progress points to a promising future with more sophisticated methods, applications, datasets, and benchmarks for various fields. Furthermore, exploring LLM-MA systems through lenses like cognitive science [Sumers _et al._ , 2023], symbolic AI, cybernetics, complex systems, and collective intelligence could lead to a deeper understanding and innovative applications in this fast-evolving area. 

## **6.2 Addressing Hallucination** 

The hallucination problem, where LLMs produce factually incorrect text, is a significant challenge [Huang _et al._ , 2023b]. In LLM-MA, this challenge is amplified as one agent’s hallucination can have a cascading effect. Addressing this in LLM-MA is critical and complex, requiring not only the correction of individual errors but also control over information flow between agents to stop the spread of inaccuracies. 

## **6.3 Acquiring Collective Intelligence** 

In traditional multi-agent systems, agents often use reinforcement learning to learn from offline training datasets. However, LLM-MA systems mainly learn from instant feedback as outlined in Section 3. This learning style requires a reliable interactive environment, which is challenging for LLM-MA scenarios. In addition, current research mainly uses _memory retrieval_ and _self-evolution_ for individual agent adjustment. However, they overlook the synergistic effects that can emerge from coordinated multi-agent interactions. Hence, jointly adjusting multiple agents and achieving optimal collective intelligence remains a critical challenge in LLM-MA. 

## **6.4 Scaling Up LLM-MA Systems** 

Scaling up LLM-MA systems poses challenges in computational demand and memory, as each agent requires significant resources. Additionally, as the number of agents in an LLM-MA system increases, additional complexities and research opportunities emerge such as efficient agent coordination, communication, and exploring the scaling laws of multiagents that govern the behavior and efficiency of LLM-MA systems as they grow larger. As highlighted in [Dibia, 2023], designing advanced _agents orchestration_ methodologies is increasingly important. These aim to optimize workflows, task assignments tailored to different agents, and communication patterns across agents such as communication constraints, facilitating harmonious operation among agents, and minimizing conflicts and redundancies. These aspects highlight the need for innovative solutions to optimize LLM-MA systems, making them both effective and resource-efficient. 

## **6.5 Evaluation and Benchmarks** 

We identify two major challenges in benchmarking LLMMA. Firstly, as noted in [Xu _et al._ , 2023a], most existing research evaluates individual agents’ capabilities in narrow scenarios, often overlooking the broader and complex emergent behaviors crucial in LLM-MA systems. Secondly, as outlined in Section 5, there is a notable lack of comprehensive benchmarks across several domains, hindering the accurate assessment of LLM-MA’s full potential in these important fields. 

# **7 Conclusion** 

LLM-MA has shown inspiring collective intelligence, attracting growing research interest. In this survey, we systematically review LLM-MA systems by examining different aspects of its operational frameworks. We also summarized its applications in problem-solving and world simulation. By also highlighting the commonly used datasets and benchmarks and discussing challenges and future opportunities, we hope that this survey can serve as a useful resource for researchers across various research fields, inspiring future research to explore the potential of LLM-MA. 

# **Acknowledgments** 

This work was supported by the National Science Foundation (CHE–2202693) through the NSF Center for ComputerAssisted Synthesis (C-CAS). 

# **References** 

- [Agashe _et al._ , 2023] Saaket Agashe, Yue Fan, and Xin Eric Wang. Evaluating multi-agent coordination abilities in large language models. _arXiv preprint arXiv:2310.03903_ , 2023. 

- [Aher _et al._ , 2023] Gati V Aher, Rosa I Arriaga, and Adam Tauman Kalai. Using large language models to simulate multiple humans and replicate human subject studies. In _International Conference on Machine Learning_ , pages 337–371. PMLR, 2023. 

- [Akata _et al._ , 2023] Elif Akata, Lion Schulz, Julian Coda-Forno, Seong Joon Oh, Matthias Bethge, and Eric Schulz. Playing repeated games with large language models. _arXiv preprint arXiv:2305.16867_ , 2023. 

- [Chan _et al._ , 2023] Chi-Min Chan, Weize Chen, Yusheng Su, Jianxuan Yu, Wei Xue, Shanghang Zhang, Jie Fu, and Zhiyuan Liu. Chateval: Towards better llm-based evaluators through multiagent debate. _arXiv preprint arXiv:2308.07201_ , 2023. 

- [Chen _et al._ , 2023a] Guangyao Chen, Siwei Dong, et al. Autoagents: A framework for automatic agent generation. _arXiv preprint arXiv:2309.17288_ , 2023. 

- [Chen _et al._ , 2023b] Huaben Chen, Wenkang Ji, et al. Multi-agent consensus seeking via large language models. _arXiv preprint arXiv:2310.20151_ , 2023. 

- [Chen _et al._ , 2023c] Weize Chen, Yusheng Su, et al. Agentverse: Facilitating multi-agent collaboration and exploring emergent behaviors in agents. _arXiv preprint arXiv:2308.10848_ , 2023. 

- [Chen _et al._ , 2023d] Yongchao Chen, Arkin, et al. Scalable multirobot collaboration with large language models: Centralized or decentralized systems? _arXiv preprint arXiv:2309.15943_ , 2023. 

8055 

Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence (IJCAI-24) Survey Track 

- [Dibia, 2023] Victor Dibia. Multi-agent llm applications — a review of current research, tools, and challenges, 2023. 

- [Dong _et al._ , 2022] Qingxiu Dong, Lei Li, Damai Dai, Ce Zheng, Zhiyong Wu, Baobao Chang, Xu Sun, Jingjing Xu, and Zhifang Sui. A survey on in-context learning. _arXiv preprint arXiv:2301.00234_ , 2022. 

- [Dong _et al._ , 2023] Yihong Dong, Xue Jiang, Zhi Jin, and Ge Li. Self-collaboration code generation via chatgpt. _arXiv preprint arXiv:2304.07590_ , 2023. 

- [Du _et al._ , 2023] Yilun Du, Shuang Li, Antonio Torralba, Joshua B Tenenbaum, and Igor Mordatch. Improving factuality and reasoning in language models through multiagent debate. _arXiv preprint arXiv:2305.14325_ , 2023. 

- [Fan _et al._ , 2023] Caoyun Fan, Jindou Chen, et al. Can large language models serve as rational players in game theory? a systematic analysis. _arXiv preprint arXiv:2312.05488_ , 2023. 

- [Farmer and Axtell, 2022] J. Doyne Farmer and Robert L. Axtell. Agent-Based Modeling in Economics and Finance: Past, Present, and Future. INET Oxford Working Papers 2022-10, June 2022. 

- [Gao _et al._ , 2023a] Chen Gao, Xiaochong Lan, et al. S<sup>3</sup> : Social-network simulation system with large language modelempowered agents. _arXiv preprint arXiv:2307.14984_ , 2023. 

- [Gao _et al._ , 2023b] Yunfan Gao, Yun Xiong, Xinyu Gao, Kangxiang Jia, Jinliu Pan, Yuxi Bi, Yi Dai, Jiawei Sun, and Haofen Wang. Retrieval-augmented generation for large language models: A survey. _arXiv preprint arXiv:2312.10997_ , 2023. 

- [Geva _et al._ , 2021] Mor Geva, Daniel Khashabi, Elad Segal, Tushar Khot, Dan Roth, and Jonathan Berant. Did aristotle use a laptop? a question answering benchmark with implicit reasoning strategies. _Transactions of the Association for Computational Linguistics_ , 9:346–361, 2021. 

- [Hendrycks _et al._ , 2020] Dan Hendrycks, Collin Burns, et al. Measuring massive multitask language understanding. _arXiv preprint arXiv:2009.03300_ , 2020. 

- [Hong _et al._ , 2023] Sirui Hong, Xiawu Zheng, et al. Metagpt: Meta programming for multi-agent collaborative framework. _arXiv preprint arXiv:2308.00352_ , 2023. 

- [Horton, 2023] John J Horton. Large language models as simulated economic agents: What can we learn from homo silicus? Technical report, National Bureau of Economic Research, 2023. 

- [Hua _et al._ , 2023] Wenyue Hua, Lizhou Fan, Lingyao Li, Kai Mei, Jianchao Ji, Yingqiang Ge, Libby Hemphill, and Yongfeng Zhang. War and peace (waragent): Large language modelbased multi-agent simulation of world wars. _arXiv preprint arXiv:2311.17227_ , 2023. 

- [Huang _et al._ , 2023a] Dong Huang, Qingwen Bu, Jie M Zhang, Michael Luck, and Heming Cui. Agentcoder: Multi-agent-based code generation with iterative testing and optimisation. _arXiv preprint arXiv:2312.13010_ , 2023. 

- [Huang _et al._ , 2023b] Lei Huang, Weijiang Yu, et al. A survey on hallucination in large language models: Principles, taxonomy, challenges, and open questions. _arXiv preprint arXiv:2311.05232_ , 2023. 

- [Kaiya _et al._ , 2023] Zhao Kaiya, Michelangelo Naim, et al. Lyfe agents: Generative agents for low-cost real-time social interactions. _arXiv preprint arXiv:2310.02172_ , 2023. 

- [Khot _et al._ , 2022] Tushar Khot, Harsh Trivedi, Matthew Finlayson, Yao Fu, Kyle Richardson, Peter Clark, and Ashish Sabharwal. Decomposed prompting: A modular approach for solving complex tasks. _arXiv preprint arXiv:2210.02406_ , 2022. 

- [Kovaˇc _et al._ , 2023] Kovaˇc, Portelas, et al. The socialai school: Insights from developmental psychology towards artificial sociocultural agents. _arXiv preprint arXiv:2307.07871_ , 2023. 

- [Lewis _et al._ , 2020] Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich K¨uttler, Mike Lewis, Wen-tau Yih, Tim Rockt¨aschel, et al. Retrieval-augmented generation for knowledge-intensive nlp tasks. _Advances in Neural Information Processing Systems_ , 33:9459–9474, 2020. 

- [Lex and Schedl, 2022] Elisabeth Lex and Markus Schedl. Psychology-informed recommender systems: A human-centric perspective on recommender systems. CHIIR ’22. ACM, 2022. 

- [Li _et al._ , 2023a] Chao Li, Xing Su, et al. Quantifying the impact of large language models on collective opinion dynamics. _arXiv preprint arXiv:2308.03313_ , 2023. 

- [Li _et al._ , 2023b] Guohao Li, Hammoud, et al. Camel: Communicative agents for” mind” exploration of large scale language model society. _arXiv preprint arXiv:2303.17760_ , 2023. 

- [Li _et al._ , 2023c] Huao Li, Yu Quan Chong, Simon Stepputtis, Joseph Campbell, Dana Hughes, Michael Lewis, and Katia Sycara. Theory of mind for multi-agent collaboration via large language models. _arXiv preprint arXiv:2310.10701_ , 2023. 

- [Li _et al._ , 2023d] Minghao Li, Yingxiu Zhao, Bowen Yu, Feifan Song, Hangyu Li, Haiyang Yu, Zhoujun Li, Fei Huang, and Yongbin Li. Api-bank: A comprehensive benchmark for toolaugmented llms. In _The 2023 Conference on Empirical Methods in Natural Language Processing_ , 2023. 

- [Li _et al._ , 2023e] Nian Li, Chen Gao, Yong Li, and Qingmin Liao. Large language model-empowered agents for simulating macroeconomic activities. _arXiv preprint arXiv:2310.10436_ , 2023. 

- [Li _et al._ , 2023f] Siyu Li, Jin Yang, et al. Are you in a masquerade? exploring the behavior and impact of large language model driven social bots in online social networks. _arXiv preprint arXiv:2307.10337_ , 2023. 

- [Li _et al._ , 2023g] Yang Li, Yangyang Yu, Haohang Li, Zhi Chen, and Khaldoun Khashanah. Tradinggpt: Multi-agent system with layered memory and distinct characters for enhanced financial trading performance. _arXiv preprint arXiv:2309.03736_ , 2023. 

- [Li _et al._ , 2023h] Yuan Li, Yixuan Zhang, et al. Metaagents: Simulating interactions of human behaviors for llm-based taskoriented coordination via collaborative generative agents. _arXiv preprint arXiv:2310.06500_ , 2023. 

- [Light _et al._ , 2023a] Jonathan Light, Min Cai, et al. From text to tactic: Evaluating llms playing the game of avalon. _arXiv preprint arXiv:2310.05036_ , 2023. 

- [Light _et al._ , 2023b] Jonathan Light, Min Cai, Sheng Shen, and Ziniu Hu. Avalonbench: Evaluating llms playing the game of avalon. In _NeurIPS 2023 Foundation Models for Decision Making Workshop_ , 2023. 

- [Liu _et al._ , 2023] Zijun Liu, Yanzhe Zhang, et al. Dynamic llmagent network: An llm-agent collaboration framework with agent team optimization. _arXiv preprint arXiv:2310.02170_ , 2023. 

- [Mandi _et al._ , 2023] Zhao Mandi, Shreeya Jain, and Shuran Song. Roco: Dialectic multi-robot collaboration with large language models. _arXiv preprint arXiv:2307.04738_ , 2023. 

- [Mao _et al._ , 2023] Shaoguang Mao, Yuzhe Cai, et al. Alympics: Language agents meet game theory. _arXiv preprint arXiv:2311.03220_ , 2023. 

8056 

Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence (IJCAI-24) Survey Track 

[Moura, 2023] Jo˜ao Moura. Crewai. https://github.com/ joaomdmoura/crewAI, 2023. 

- [Mukobi _et al._ , 2023] Gabriel Mukobi, Hannah Erlebach, et al. Welfare diplomacy: Benchmarking language model cooperation. _arXiv preprint arXiv:2310.08901_ , 2023. 

- [Nascimento _et al._ , 2023] Nathalia Nascimento, Paulo Alencar, and Donald Cowan. Self-adaptive large language model (llm)-based multiagent systems. In _ACSOS-C_ , pages 104–109. IEEE, 2023. 

- [Navid _et al._ , 2023] Navid, Majumdar, et al. Generative agentbased modeling: Unveiling social system dynamics through coupling mechanistic models with generative artificial intelligence. _arXiv preprint arXiv:2309.11456_ , 2023. 

- [Park _et al._ , 2022] Joon Sung Park, Lindsay Popowski, et al. Social simulacra: Creating populated prototypes for social computing systems. In _UIST_ , pages 1–18, 2022. 

- [Park _et al._ , 2023] Joon Sung Park, Joseph C O’Brien, et al. Generative agents: Interactive simulacra of human behavior. _arXiv preprint arXiv:2304.03442_ , 2023. 

- [Qian _et al._ , 2023] Chen Qian, Xin Cong, Cheng Yang, Weize Chen, Yusheng Su, Juyuan Xu, Zhiyuan Liu, and Maosong Sun. Communicative agents for software development. _arXiv preprint arXiv:2307.07924_ , 2023. 

- [Ruan _et al._ , 2023] Jingqing Ruan, Yihong Chen, Bin Zhang, Zhiwei Xu, Tianpeng Bao, Guoqing Du, Shiwei Shi, Hangyu Mao, Ziyue Li, Xingyu Zeng, et al. Tptu: large language modelbased ai agents for task planning and tool usage. _arXiv preprint arXiv:2308.03427_ , 2023. 

- [Shinn _et al._ , 2023] Noah Shinn, Federico Cassano, et al. Reflexion: Language agents with verbal reinforcement learning, 2023. 

- [Sumers _et al._ , 2023] Theodore R Sumers, Shunyu Yao, et al. Cognitive architectures for language agents. _arXiv preprint arXiv:2309.02427_ , 2023. 

- [Tang _et al._ , 2023] Xiangru Tang, Anni Zou, et al. Medagents: Large language models as collaborators for zero-shot medical reasoning, 2023. 

- [Wang _et al._ , 2021] Zijie J. Wang, Dongjin Choi, Shenyu Xu, and Diyi Yang. Putting humans in the natural language processing loop: A survey, 2021. 

- [Wang _et al._ , 2023a] Kuan Wang, Yadong Lu, et al. Adapting llm agents through communication, 2023. 

- [Wang _et al._ , 2023b] Lei Wang, Chen Ma, et al. A survey on large language model based autonomous agents, 2023. 

- [Wang _et al._ , 2023c] Shenzhi Wang, Chang Liu, et al. Avalon’s game of thoughts: Battle against deception through recursive contemplation. _arXiv preprint arXiv:2310.01320_ , 2023. 

- [Weiss _et al._ , 2024] Martin Weiss, Nasim Rahaman, Manuel Wuthrich, Yoshua Bengio, Li Erran Li, Bernhard Sch¨olkopf, and Christopher Pal. Rethinking the buyer’s inspection paradox in information markets with language agents, 2024. 

- [Weng, 2023] Lilian Weng. Llm powered autonomous agents. https://lilianweng.github.io/posts/2023-06-23-agent/, 2023. 

- [Williams _et al._ , 2023] Ross Williams, Niyousha Hosseinichimeh, et al. Epidemic modeling with generative agents. _arXiv preprint arXiv:2307.04986_ , 2023. 

- [Wu _et al._ , 2023] Qingyun Wu, Gagan Bansal, et al. Autogen: Enabling next-gen llm applications via multi-agent conversation framework. _arXiv preprint arXiv:2308.08155_ , 2023. 

- [Xi _et al._ , 2023] Zhiheng Xi, Wenxiang Chen, et al. The rise and potential of large language model based agents: A survey, 2023. 

- [Xiao _et al._ , 2023] Bushi Xiao, Ziyuan Yin, et al. Simulating public administration crisis: A novel generative agent-based simulation system to lower technology barriers in social science research. _arXiv preprint arXiv:2311.06957_ , 2023. 

- [Xie _et al._ , 2023] Tianbao Xie, Fan Zhou, et al. Openagents: An open platform for language agents in the wild. _arXiv preprint arXiv:2310.10634_ , 2023. 

- [Xiong _et al._ , 2023] Kai Xiong, Xiao Ding, et al. Examining interconsistency of large language models collaboration: An in-depth analysis via debate, 2023. 

- [Xu _et al._ , 2023a] Lin Xu, Zhiyuan Hu, et al. Magic: Investigation of large language model powered multi-agent in cognition, adaptability, rationality and collaboration, 2023. 

- [Xu _et al._ , 2023b] Yuzhuang Xu, Shuo Wang, et al. Exploring large language models for communication games: An empirical study on werewolf. _arXiv preprint arXiv:2309.04658_ , 2023. 

- [Xu _et al._ , 2023c] Zelai Xu, Chao Yu, et al. Language agents with reinforcement learning for strategic play in the werewolf game. _arXiv preprint arXiv:2310.18940_ , 2023. 

- [Yao _et al._ , 2023] Shunyu Yao, Dian Yu, et al. Tree of thoughts: Deliberate problem solving with large language models, 2023. 

- [Yu _et al._ , 2023] Bangguo Yu, Hamidreza Kasaei, and Ming Cao. Co-navgpt: Multi-robot cooperative visual semantic navigation using large language models, 2023. 

- [Zhang _et al._ , 2023a] An Zhang, Leheng Sheng, Yuxin Chen, Hao Li, Yang Deng, Xiang Wang, and Tat-Seng Chua. On generative agents in recommendation. _arXiv preprint arXiv:2310.10108_ , 2023. 

- [Zhang _et al._ , 2023b] Ceyao Zhang, Kaijie Yang, et al. Proagent: Building proactive cooperative ai with large language models. _arXiv preprint arXiv:2308.11339_ , 2023. 

- [Zhang _et al._ , 2023c] Hongxin Zhang, Weihua Du, et al. Building cooperative embodied agents modularly with large language models. _arXiv preprint arXiv:2307.02485_ , 2023. 

- [Zhang _et al._ , 2023d] Jintian Zhang, Xin Xu, and Shumin Deng. Exploring collaboration mechanisms for llm agents: A social psychology view, 2023. 

- [Zhang _et al._ , 2023e] Junjie Zhang, Yupeng Hou, et al. Agentcf: Collaborative learning with autonomous language agents for recommender systems, 2023. 

- [Zhao _et al._ , 2023] Qinlin Zhao, Jindong Wang, et al. Competeai: Understanding the competition behaviors in large language model-based agents, 2023. 

- [Zheng _et al._ , 2023] Zhiling Zheng, Oufan Zhang, et al. Chatgpt research group for optimizing the crystallinity of mofs and cofs. _ACS Central Science_ , 9(11):2161–2170, 2023. 

- [Zhou _et al._ , 2023a] Wangchunshu Zhou, Yuchen Eleanor Jiang, et al. Agents: An open-source framework for autonomous language agents. _arXiv preprint arXiv:2309.07870_ , 2023. 

- [Zhou _et al._ , 2023b] Xuhui Zhou, Hao Zhu, Leena Mathur, Ruohong Zhang, Haofei Yu, Zhengyang Qi, Louis-Philippe Morency, Yonatan Bisk, Daniel Fried, Graham Neubig, et al. Sotopia: Interactive evaluation for social intelligence in language agents. _arXiv preprint arXiv:2310.11667_ , 2023. 

- [Ziems _et al._ , 2023] Caleb Ziems, Omar Shaikh, et al. Can large language models transform computational social science? _Computational Linguistics_ , pages 1–53, 2023. 

8057 

