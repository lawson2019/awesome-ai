# 场景选型：数据与自动化

> 站点场景入口：[数据与自动化](https://lawson2019.github.io/awesome-ai/?scene=数据与自动化)（归属条目 90 条）。本文只做选型思路与本站条目举例，具体 star、最后提交与许可以站点详情页抓取快照为准。

## 这个场景到底在选什么

「数据与自动化」场景收录的是采集网页数据、操作浏览器和电脑、把重复流程自动化的 AI 工具。选型先分清楚三层：采集层解决「拿到干净文本或结构化数据」，浏览器 / 电脑操作层解决「让 AI 操控界面完成任务」，自动化编排层解决「定时、重试、落库」。工具横跨站内「工具与协议 / 爬虫与采集」「工具与协议 / 浏览器操作」「工具与协议 / 电脑操作」。

## 关键判断维度

### 1. 采集目标：喂 RAG 的文本，还是结构化字段

喂给知识库的内容优先要干净 markdown；业务抽取则要稳定的字段定位和反爬应对。两类需求对框架的选择不一样。

- 本站举例：[Crawl4AI](https://lawson2019.github.io/awesome-ai/entry/crawl4ai/)（工具与协议 / 爬虫与采集）把网页转成干净 markdown，自带抽取、分块和并发，喂 RAG 最省事；反爬站点要自己配代理和指纹，默认配置跑不动大站，别拿它硬刚 Cloudflare。
- 本站举例：[Firecrawl](https://lawson2019.github.io/awesome-ai/entry/firecrawl/)（工具与协议 / 爬虫与采集）整站抓取并输出 markdown 或结构化数据，云版和自托管都有，接工作流快；自托管要 Redis 加 Playwright，机器开销不小，云版按页计费，抓大站先估算。
- 本站举例：[Scrapling](https://lawson2019.github.io/awesome-ai/entry/scrapling/)（工具与协议 / 爬虫与采集）是自修复选择器的 Python 爬虫框架，页面改版后元素能自动重定位，另带 LLM 抽取与 Agent Skill；重度反爬站点仍需自行配代理与浏览器上下文，AI 抽取依赖外接模型 Key。

### 2. 界面操作：确定性脚本，还是 AI 决策

规则稳定的流程用传统浏览器自动化更可控；需要理解页面内容、动态找元素的任务，再接 AI 操作层。二者也可以组合：脚本做骨架，AI 补判断。

- 本站举例：[Playwright](https://lawson2019.github.io/awesome-ai/entry/playwright/)（工具与协议 / 浏览器操作）一套 API 驱动 Chromium、Firefox、WebKit，脚本与测试共用；本身是测试自动化框架，不做页面理解，AI 决策需另接 Agent 层或其 MCP 服务。
- 本站举例：[Browser Use](https://lawson2019.github.io/awesome-ai/entry/browser-use/)（工具与协议 / 浏览器操作）用 LLM 直接操作真实浏览器，DOM 加视觉混合定位，Python 上手最快；页面结构一变就容易点错，生产要加断言和重试，别把关键流程裸交给它。

### 3. 电脑操作的权限边界

让工具在本地写代码、跑命令、改文件等于开放了系统级权限，必须先想清楚隔离方案；不同操作系统的体验差异也要提前确认。

- 本站举例：[Open Interpreter](https://lawson2019.github.io/awesome-ai/entry/open-interpreter/)（工具与协议 / 电脑操作）一句话让它在本地写代码、跑命令、改文件，相当于长出手的聊天框；默认权限很大，必须放容器里跑，Windows 上体验明显弱于 macOS。

### 4. 无代码场景与授权成本

非工程团队可以用可视化爬虫降低门槛，但要注意这类工具的许可条款和部署链路，商用前逐条核对授权。

- 本站举例：[EasySpider](https://lawson2019.github.io/awesome-ai/entry/easyspider/)（工具与协议 / 爬虫与采集）是无代码可视化爬虫，浏览器扩展做操作台，点选元素后批量翻页抽取并落库；AGPL-3.0，商用闭源需评估授权，Electron 主程序加扩展加执行端三部分，编译部署链路较长。

## 推荐组合

- **RAG 语料流水线**：Crawl4AI 或 Firecrawl 负责抓取与转 markdown，按来源量选择自托管或云版；抽取字段不稳定时再用 Scrapling 的自修复选择器兜底。
- **稳定业务流程**：Playwright 写确定性脚本做骨架，需要页面理解的环节接 Browser Use 这类 AI 操作层；关键步骤保留断言、截图和重试日志。
- **本地自动化试验**：Open Interpreter 只在容器或虚拟机里使用，先跑只读、低风险任务，确认行为后再放开写权限。
- **非工程团队采集**：EasySpider 这类无代码工具适合快速落地，立项前确认 AGPL 授权对自身业务的影响，以及部署维护成本。

## 常见误区

- **默认配置硬刚反爬**：大站、Cloudflare、登录态场景要提前准备代理、指纹和验证码方案，采集工具本身不绕过法律与站点规则。
- **AI 操作不加护栏**：LLM 定位会受页面改版影响，生产流程必须有断言、重试和人工兜底，不能把交易、提交等关键动作裸交给模型。
- **权限失控**：电脑操作类工具默认权限大，先隔离环境再运行，留意操作系统兼容性。
- **忽略许可与成本**：AGPL 类工具对闭源商用有约束，云采集服务按页 / 按量计费，上线前先估算规模与账单。

## 延伸浏览

- 按类型浏览：[爬虫与采集](https://lawson2019.github.io/awesome-ai/?type=工具与协议&sub=爬虫与采集)、[浏览器操作](https://lawson2019.github.io/awesome-ai/?type=工具与协议&sub=浏览器操作)、[电脑操作](https://lawson2019.github.io/awesome-ai/?type=工具与协议&sub=电脑操作)
- 同场景其他条目：[数据与自动化场景全量](https://lawson2019.github.io/awesome-ai/?scene=数据与自动化)
