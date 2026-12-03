# 场景选型：编程开发

> 站点场景入口：[编程开发](https://lawson2019.github.io/awesome-ai/?scene=编程开发)（归属条目 401 条）。本文只做选型思路与本站条目举例，具体 star、最后提交与许可以站点详情页抓取快照为准。

## 这个场景到底在选什么

「编程开发」场景收录的是帮你写代码、读代码、审代码和搭开发流程的 AI 工具。选型的核心问题不是「哪个框架最火」，而是：你的任务是从零生成一个项目，还是改造现有代码；你需要一个人在终端里结对编程，还是需要一整套能在沙箱里跑完闭环的自主工程师；以及这套工具和你现有的模型、权限、git 工作流怎么接。

这个场景在站内横跨多个类型：编码 Agent 在「Agent / 编码与开发 Agent」，编排与多智能体方案在「Agent / 编排架构」「Agent / 多智能体」，可复用的工作方法沉淀在「工具与协议 / Skill」。

## 关键判断维度

### 1. 任务形态：改现有代码，还是从零生成

偏改造存量代码的工具，强项是读懂仓库上下文、按 diff 提交；偏自主执行的工具，强项是拆任务、跑命令、改文件、自测。两者对资源和模型的要求完全不同。

- 本站举例：[Aider](https://lawson2019.github.io/awesome-ai/entry/aider/)（Agent / 编码与开发 Agent）是终端结对编程工具，git 集成舒服，但偏改现有代码，不适合从零生成大项目。
- 本站举例：[OpenHands](https://lawson2019.github.io/awesome-ai/entry/openhands/)（Agent / 编码与开发 Agent）在沙箱里跑完整个开发闭环，资源消耗大，任务成功率仍高度依赖底层模型。

### 2. 运行外壳：你要的是循环工具，还是编排骨架

单 Agent 运行外壳管循环、上下文、工具、权限和会话；编排框架管多个角色、状态流转和 handoff。先想清楚自己缺哪一层，不要拿编排框架去解决单 Agent 的上下文问题。

- 本站举例：[DeepSeek Harness](https://lawson2019.github.io/awesome-ai/entry/deepseek-harness/)（Agent / Agent Harness）是插件化的 Agent 运行框架，强调一切皆插件与可组合；生态较新，文档与示例还在补。
- 本站举例：[LangGraph](https://lawson2019.github.io/awesome-ai/entry/langgraph/)（Agent / 编排架构）用状态图描述 Agent，是生产环境里常被选中的编排框架；灵活换来心智负担，简单任务会显得重。

### 3. 协作模式：单干，还是角色分工

流程明确、可以拆成固定角色的任务，适合多智能体框架；需要动态分支和错误恢复的复杂流程，图模型式的编排更可控。

- 本站举例：[CrewAI](https://lawson2019.github.io/awesome-ai/entry/crewai/)（Agent / 多智能体）角色分工、上手快，适合流程明确的任务；复杂分支与错误恢复不如图模型可控。

### 4. 工作方法能不能沉淀成可复用技能

团队里反复出现的评审、测试、计划动作，适合固化成 Skill，而不是每次口头交代给模型。

- 本站举例：[Superpowers](https://lawson2019.github.io/awesome-ai/entry/superpowers/)（工具与协议 / Skill）把「先想清楚再写代码」落成一套可安装技能，覆盖计划、测试、评审；它改变的是工作方式，不按流程走会觉得别扭。

### 5. 接入方式与可移植性

工具绑不绑死某一家模型、能不能接本地 Ollama、权限边界在哪里，决定了它能不能进你的日常开发环境。

- 本站举例：[OpenCode](https://lawson2019.github.io/awesome-ai/entry/opencode/)（Agent / 编码与开发 Agent）是开源编码 Agent，多模型可切换，TUI 体验完整；注意仓库地址迁移过，认准新地址。

## 推荐组合

- **日常改代码**：Aider + 一个编排清晰的项目结构。终端里结对、git 提交可追溯，适合持续维护存量仓库；不要指望它一次性生成完整新项目。
- **需要自主跑闭环**：OpenHands 放在隔离沙箱里，配一个能力足够的底层模型，先在低风险任务上验证成功率，再放开权限。
- **团队流程固化**：Superpowers 这类 Skill 配合 LangGraph 这类编排骨架——方法层沉淀可复用动作，流转层处理多步骤状态。
- **多角色流程**：流程稳定、角色清晰时用 CrewAI；一旦出现复杂分支、人工介入点和错误恢复需求，再评估迁到图模型编排。

## 常见坑

- **把编排框架当 Harness 用**：框架解决流转，不替你管单 Agent 的上下文、权限和会话，两层需求别混。
- **裸交关键流程给自主 Agent**：浏览器、文件、命令权限都要先放容器或沙箱，生产流程加断言和重试。
- **只看 star 选工具**：编码类工具对底层模型依赖很强，高星项目在弱模型上照样跑不动；详情页的「已知的坑」比 star 更值得看。
- **忽略迁移与版本风险**：部分项目仓库地址迁移过、API 还在快速变动，升级前先锁版本、看维护状态。

## 延伸浏览

- 按类型浏览：[Agent 编排架构](https://lawson2019.github.io/awesome-ai/?type=Agent&sub=编排架构)、[编码与开发 Agent](https://lawson2019.github.io/awesome-ai/?type=Agent&sub=编码与开发%20Agent)
- 同场景其他条目：[编程开发场景全量](https://lawson2019.github.io/awesome-ai/?scene=编程开发)
