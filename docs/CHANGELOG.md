# 2026-12-23 · v0.18.2 · 每日收录（1857 → 1882）

- **新增 25 条**：GitHub 22 条、HF 开放权重 3 条。GitHub：NOCA（NVIDIA/NOCA，工具与协议 / 电脑操作，次归评测与观测 / 评测框架）、Google Agent Skills（google/skills，工具与协议 / Skill）、Multica（multica-ai/multica，Agent / ADE / 工作台，次归编排架构）、OpenMAIC（THU-MAIC/OpenMAIC，Agent / 垂直与办公 Agent，次归多智能体）、AI Job Search（ai-job-search-dev/ai-job-search，Agent / 垂直与办公 Agent）、LobsterAI（netease-youdao/LobsterAI，Agent / 个人助理，次归工具与协议 / 电脑操作）、CUGA（cuga-project/cuga-agent，Agent / Agent Harness，次归垂直与办公 Agent）、Open Artifacts（openartifactsai/open-artifacts，工具与协议 / Skill）、Plano（katanemo/plano，推理与训练 / API 网关与路由，次归评测与观测 / 可观测与追踪）、HyperQwen（syv-ai/HyperQwen，推理与训练 / 推理服务与部署）、TensorFold（ashhart/TensorFold，推理与训练 / 推理引擎）、ExLlamaV3（turboderp-org/exllamav3，推理与训练 / 推理引擎）、InferSSD（wici-ai/inferssd，推理与训练 / 推理引擎）、React Native ExecuTorch（software-mansion/react-native-executorch，推理与训练 / 端侧推理）、UQLM（cvs-health/uqlm，评测与观测 / 评测框架）、WebsiteBench（TIGER-AI-Lab/WebsiteBench，评测与观测 / 评测基准）、Prismor（PrismorSec/prismor，评测与观测 / 安全与红队，次归可观测与追踪）、Dograh AI（dograh-hq/dograh，Agent / 垂直与办公 Agent，次归生成媒体 / 语音音频）、AuK（Tencent-Hunyuan/AuK，生成媒体 / 语音音频）、Irodori-TTS（Aratako/Irodori-TTS，生成媒体 / 语音音频）、SpannerCG（cloudspannerecosystem/spannercg，检索与知识 / GraphRAG）、Mage（microsoft/Mage，模型 / 多模态模型）。HF：Hydra 1 Flash（perplexity-ai/hydra-1-flash，模型 / LLM）、EmbeddingGemma Biomed（google/embeddinggemma-biomed，模型 / 嵌入与重排）、Chotu-TTS v0.3（KingNish/Chotu-TTS-v0.3，生成媒体 / 语音音频）。
- **分类口径**：NOCA 是多桌面 / 浏览器 / 终端安全 computer-use 研究工具包，按安全沙箱与 Agent 评测定位主归电脑操作、次归评测框架；Google Agent Skills 是 Google 官方技能集合，延续 anthropics/skills 口径落 Skill；Multica 是编码 Agent 的共享团队任务板，落 ADE / 工作台并次归编排架构；OpenMAIC 是面向课堂的多智能体系统，落垂直与办公 Agent、次归多智能体，补学习与教学场景；AI Job Search 是 Claude Code 求职流水线，落垂直与办公 Agent；LobsterAI 是网易有道全栈桌面个人 Agent，落个人助理、次归电脑操作；CUGA 是企业策略可控 Agent Harness，主归 Agent Harness、次归垂直与办公 Agent；Open Artifacts 是编码 Agent 的本地工件格式与工作台，落 Skill，场景覆盖工作与生活、内容创作；Plano 是 Agent 原生代理与数据面，主归 API 网关与路由、次归可观测与追踪；HyperQwen、TensorFold、ExLlamaV3、InferSSD 分别按推理服务与部署、推理引擎收录，React Native ExecuTorch 补端侧推理并次归编程开发；UQLM 是幻觉检测与不确定性量化库，落评测框架；WebsiteBench 是浏览器 Agent 全栈网站重建基准，落评测基准；Prismor 是 Agent 运行时安全控制面，主归安全与红队、次归可观测与追踪；Dograh AI 是开源语音 Agent 平台，主归垂直与办公 Agent、次归语音音频；AuK 与 Irodori-TTS 分别补语音生成 / 编辑与 Flow Matching 日语 TTS，连同 Chotu-TTS v0.3 落语音音频、内容创作；SpannerCG 是运行在 Google Spanner 上的团队共享代码图谱，落 GraphRAG；Mage 是微软 4B 多模态模型家族，落多模态模型；Hydra 1 Flash 是 321B MoE 研究模型，落 LLM、研究与分析；EmbeddingGemma Biomed 补生物医学多模态嵌入，落嵌入与重排。全库仍为 8 类型 / 43 二级 / 7 场景，未改 `scripts/taxonomy.py`，无二级重命名、合并或迁移，无孤立标签。
- **现有条目调整**：按 GitHub 301 迁移同步已有条目 `sst/opencode` → `anomalyco/opencode`：更新 `data/agents.json` 的 repo、`data/meta.json` 键与快照（235,368 → 235,376 star，updated 2026-12-23，MIT），并替换 `data/agents.json`、`data/devtools.json` 的 `alt` 旧仓库名；不新增重复条目，摘要 / 分类 / 场景未改。其它既有条目未调整；v15 的 Harness / ADE / 编排架构三分与 v15.2 默认星数排序保持不变。
- **数据口径**：条目 1857 → 1882；类型归属 1927 → 1956，二级 1981 → 2014，场景 1879 → 1908；多归属 135 → 145 条（7.3% → 7.7%）。类型：模型 288→291、Agent 376→382、工具与协议 372→376、检索与知识 155→156、推理与训练 227→233、评测与观测 130→135、生成媒体 264→268，清单 115 不变。二级：LLM 109→110、多模态模型 95→96、嵌入与重排 26→27、编排架构 75→76、Agent Harness 27→28、ADE / 工作台 29→30、多智能体 48→49、个人助理 42→43、垂直与办公 Agent 53→57、Skill 121→123、电脑操作 40→42、GraphRAG 32→33、推理引擎 36→39、推理服务与部署 36→37、API 网关与路由 36→37、端侧推理 38→39、评测基准 36→37、评测框架 28→30、安全与红队 38→39、可观测与追踪 32→34、语音音频 86→90。场景：编程开发 460→465、工作与生活 196→201、研究与分析 437→442、内容创作 350→354、学习与教学 120→121、数据与自动化 104→106、模型与部署 212→219。
- **许可与门槛提示**：25 条全部达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录；GitHub 最低为 WebsiteBench 1,155 star、InferSSD 1,179 star、UQLM 1,217 star，HF 最低为 Hydra 1 Flash 313 likes / 1,698 下载，其余两条为 EmbeddingGemma Biomed 319 likes / 1,847 下载、Chotu-TTS v0.3 333 likes / 2,167 下载。MIT：OpenMAIC、AI Job Search、LobsterAI、ExLlamaV3、Aratako/Irodori-TTS、SpannerCG、Mage、Hydra 1 Flash（HF 标 mit）；React Native ExecuTorch 与 AuK 源码 LICENSE 为 MIT、GitHub 未识别，meta 记 not identifiable by github；Apache-2.0：NOCA、Google Agent Skills、CUGA、Open Artifacts、Plano、HyperQwen、TensorFold、InferSSD、UQLM、WebsiteBench、Prismor、Chotu-TTS v0.3（HF 标 apache-2.0）；Dograh AI 为 BSD-2-Clause；Multica 为以 Apache 2.0 为基础的 Multica License（server/ee 与 packages/ee 另授权，GitHub 未识别）；EmbeddingGemma Biomed 为 Health AI Developer Foundations 自定义许可（HF 标 other，自动门控，需同意条款）。已知限制：NOCA 为实验性研究工具包并依赖 NVIDIA OpenShell 沙箱；HyperQwen 需要 Linux/WSL2、Docker 与 NVIDIA Container Toolkit；ExLlamaV3 与 InferSSD 面向特定 GPU / 后端，InferSSD 依赖 SSD 容量；React Native ExecuTorch 需预导出 `.pte` 或自带模型；Multica 许可含附加条件；EmbeddingGemma Biomed 需接受门控条款；Hydra 1 Flash 与 Chotu-TTS v0.3 为 HF 权重、无独立 GitHub 主仓；以上硬信息已写入字段与摘要，不使用已移除的 notes 字段。
- **未收录**：`NVIDIA/skills`（4,591 star，延续 12-17 厂商技能目录而非单一工具口径）；`facebook/dinov3-vitl16-pretrain-lvd1689m`（HF 3,787 likes / 586,805 下载，较早视觉骨干且 gated manual，延续 12-19 口径）；`Sandflow/dust-research-v1-9b`（515 likes / 4,215 下载，CC-BY-NC 且与库内 sand3d 同源）；`sabicap/sabi-noema-1.5`（347 likes / 1,918 下载，先观察）；`kyutai/pocket-tts` 对应库内 `kyutai-labs/pocket-tts`，不重复收录；`mindsdb/mindshub`（39,920 star，平台主仓且与 ADE / 工作台定位重叠）、`algorithmicsuperintelligence/optillm`（4,370 star，与 Plano 同类 API 代理）、`OpenMOSS/MOSS-TTSD`（1,436 star，与库内 MOSS-TTS 同族）、`ruvnet/RuVector`（4,758 star，与向量 / 记忆条目重叠）、`datadog-labs/ephyra`（1,002 star，实验性属性测试刚过门槛）、`IAHispano/Applio`、`KoljaB/RealtimeTTS`、`soniqo/speech-swift`、`Ampixa/sanoTTS`、`n4ze3m/tiny-voca`、`jianchang512/pyvideotrans`、`pollinations/pollinations`、`apple/embedding-atlas`、`AtomicBot-ai/Atomic-Chat`、`Muesli-HQ/muesli`、`ConardLi/garden-skills`、`clipy-recorder/clipy`、`hacksider/Deep-Live-Cam` 等因重叠、控量或非最新未选入；`Comfy-Org/*`、`unsloth/*`、`AtomicChat/*`、`ISTA-DASLab/*`、`OpenUncensored/*`、`SC117/*`、`strata-engine/*` 等量化 / GGUF / 打包页，`jesdga/Mistral-5-Nano-Basalt` 为库内 Basalt 配套权重，`black-forest-labs/flux-3-image-klein-comfy`、`ideogram-ai/Ideogram-4.6-dev-Comfy` 为 Comfy 打包页，均不重复收录；Meta-Llama-3-8B-Instruct、BERT、GPT-2、CLIP、T5、sentence-transformers 等经典基础模型按已有代表条目、非每日增量口径跳过。
- **数据产物**：`data/meta.json` count 1857 → 1882、generated_at 2026-12-23；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1882，README 场景表更新为 465/201/442/354/121/106/219；`scripts/build.py` APP_VERSION 0.18.1 → 0.18.2；`validate_data.py`、`sync_docs.py --check` 通过；构建 `built 1882 entries -> dist/ (3842 files)`，`data/entries.json` / `data/entries-lite.json` 的 version 0.18.2、count 1882、generated_at 2026-12-23；25 条新摘要长度 226–250 字。

# 2026-12-22 · v0.18.1 · 每日收录（1840 → 1857）

- **新增 17 条**：GitHub 11 条、HF 开放权重 6 条。GitHub：Odysseus（Agent / 个人助理）、Daily Stock Analysis（Agent / 垂直与办公 Agent）、Mirabase（Agent / 记忆，次归检索与知识 / RAG 框架）、MengTo Skills（工具与协议 / Skill，次归生成媒体 / 图像生成与 3D 与数字人、场景编程开发）、Scenario Agent Skills（工具与协议 / Skill，次归生成媒体 / 图像生成与视频生成）、Blender Anything（工具与协议 / Skill，次归生成媒体 / 3D 与数字人）、PaperDraw（工具与协议 / Skill，次归生成媒体 / 图像生成）、Bob（生成媒体 / 3D 与数字人，次归工具与协议 / MCP 服务）、Knolo（检索与知识 / RAG 框架，次归工具与协议 / MCP 服务）、owlr（评测与观测 / 可观测与追踪）、Dive Makeup（工具与协议 / 电脑操作）。HF：Quail Voice Focus（生成媒体 / 语音音频）、Caramel-2（生成媒体 / 语音音频）、Relic-Y2K-20B-Chat（模型 / LLM）、SmolSwarm-9B（模型 / LLM）、Matilda Quokka 1 40B（模型 / 多模态模型）、NVIDIA Nemotron 3.5 Decision 8B（模型 / 端侧小模型）。
- **分类口径**：Odysseus 是自托管个人 AI 工作台，按 Open WebUI 先例落个人助理、工作与生活；Daily Stock Analysis 是多市场 LLM 股票分析系统，按 TradingAgents / Vibe-Trading 先例落垂直与办公 Agent；Mirabase 以版本化文件、长期记忆与 Context Compiler 为主落记忆（次归 RAG 框架），Knolo 以可验证 Knowledge Image 与确定性检索为主落 RAG 框架（次归 MCP 服务）；MengTo Skills、Scenario Agent Skills、Blender Anything、PaperDraw 均主归 Skill，按能力分别次归图像生成 / 3D 与数字人 / 视频生成；Bob 是 Agent 原生 3D 引擎并带 MCP / 技能封装，主归 3D 与数字人、次归 MCP 服务；owlr 是编码 Agent 的 IDE 实时回放与项目地图，落可观测与追踪；Dive Makeup 按 Freefall / Opensky / DeskDive 先例落电脑操作；Quail Voice Focus 是语音前端增强模型，按 DeepFilterNet 先例落语音音频；Caramel-2 落语音音频；Relic-Y2K-20B-Chat 与 SmolSwarm-9B 落 LLM，Matilda Quokka 1 40B 落多模态模型，Nemotron 3.5 Decision 8B 是 8.49B 决策模型，按 Kev 先例落端侧小模型。全库仍为 8 类型 / 43 二级 / 7 场景，未改 `scripts/taxonomy.py`，无二级重命名、合并或迁移，无孤立标签。
- **现有条目调整**：按 GitHub 301 迁移同步已有条目 `comfyanonymous/ComfyUI` → `Comfy-Org/ComfyUI`：更新 `data/media.json` 的 repo、`data/meta.json` 键与 star 快照（152,203 → 152,373，updated 2026-12-21），并替换全库 10 处 `alt` 旧仓库名；不新增重复条目，摘要 / 分类 / 场景未改。其它既有条目未调整；v15 的 Harness / ADE / 编排架构三分与 v15.2 默认星数排序保持不变。
- **数据口径**：条目 1840 → 1857；类型归属 1903 → 1927，二级 1955 → 1981，场景 1861 → 1879；多归属 128 → 135 条（7.0% → 7.3%）。类型：模型 284→288、Agent 373→376、工具与协议 365→372、检索与知识 153→155、评测与观测 129→130、生成媒体 257→264，推理与训练 227、清单 115 不变。二级：LLM 107→109、多模态模型 94→95、端侧小模型 19→20、个人助理 41→42、垂直与办公 Agent 52→53、记忆 19→20、Skill 117→121、MCP 服务 96→98、电脑操作 39→40、RAG 框架 47→49、可观测与追踪 31→32、图像生成 77→80、视频生成 61→62、3D 与数字人 38→41、语音音频 84→86。场景：编程开发 456→460、工作与生活 194→196、研究与分析 433→437、内容创作 344→350、数据与自动化 103→104、模型与部署 211→212，学习与教学 120 不变。
- **许可与门槛提示**：17 条全部达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录；GitHub 最低为 PaperDraw 1,050 star 与 Mirabase 1,107 star，其余均 ≥1,152 star；HF 中 likes 最低为 Nemotron 3.5 Decision 313 likes（另 320–441 likes），Quail Voice Focus 为 36 likes / 12,457,975 下载，按下载门槛收录。MIT：Daily Stock Analysis、MengTo Skills、Scenario Agent Skills、Bob、Blender Anything、owlr；Apache-2.0：Mirabase、Knolo、PaperDraw、Relic-Y2K-20B-Chat、Caramel-2、SmolSwarm-9B、Matilda Quokka 1 40B；AGPL-3.0：Odysseus；Nemotron 3.5 Decision 8B 为 OpenMDW-1.1；Quail Voice Focus 为 ai-coustics 自定义模型许可（HF 标 other），推理需 SDK 许可密钥（30 天试用），不适用多人同时说话，`host` 记 partial；Dive Makeup 为 MIT + NO CLAUDE License（MITNC-1.0，源码可得，限制 Anthropic / Claude 相关方，GitHub 未识别，meta 记 not identifiable by github）。已知限制：Odysseus 为 AGPL-3.0、需自托管 Docker；Scenario Agent Skills 依赖 Scenario MCP / API Key；Caramel-2 仅英语并需 Apple Silicon / MLX；Relic-Y2K-20B-Chat 知识截止 2000 年，不能当通用现代知识模型；SmolSwarm-9B 为 Qwen3.5-9B 的 SFT，指标来自模型卡；Matilda Quokka 1 40B 加载需 `trust_remote_code` 或 vLLM 插件；Nemotron 3.5 Decision 8B 仅做分类 / 结构化决策输出，BF16 权重约 17GB、需 Ampere+ GPU，NVFP4 版本不重复收录；Quail 需 SDK Key 且为自定义许可；Dive Makeup 许可对 Anthropic 相关方设限并需自带模型 Key；Blender Anything 需 Blender 5、ffmpeg 与 Python 3.10+；PaperDraw 面向 LaTeX 论文图表并依赖编码 Agent；以上硬信息已写入字段与摘要，不再使用已移除的 notes 字段。
- **未收录**：`openai/plugins`（无 LICENSE、Codex 插件示例集合，延续 12-18 口径）；`twobirdsfly/Hentai-Park`（成人内容，不适合本索引）；`deepseek-ai/3FS`（分布式文件系统）与 `Ray-lea/Argus`（Windows 任务管理器）非 AI 工具；`HuskerMinion/techo5`（1,728 star，Echo Show 5 固件 / Home Assistant 语音卫星，AI 非主线）；`Sudhendra/pretrain-index`（1,642 star，预训练知识索引 / 资料库，非工具主线）；`RitOnchain/awesome-free-ai-apis`、`msitarzewski/agency-agents`、`f/prompts.chat` 为清单 / 提示词集合，`datawhalechina/how-agentic` 为教程书籍；`rustyardorg/rustyard`、`igorsyrbu/openboard` 为通用应用、MCP 仅为附加能力；`anomalyco/baku`（1,337 star）、`nexu-io/opentv`（2,002 star）、`cayden970207/nb3-pixel-character-craft`（1,365 star）、`mrnote-ai/MRNote`（3,954 star）、`koala73/worldmonitor`、`DimitriFourny/vibeOS`、`shanselman/gputaskman` 延续此前重叠 / 非 AI 主线 / 许可口径。HF：`argmaxinc/whisperkit-coreml`（102.9M 下载）对应库内 GitHub `argmaxinc/argmax-oss-swift`，不重复收录；`autogluon/chronos-2`（64 likes / 131.9M 下载）为旧模型且模型卡已指向 Chronos-3，`amazon/chronos-3-base` 当前 108 likes / 约 2.1 万下载未达门槛；`PrimeIntellect/INTELLECT-4`（163 likes / 1,099 下载，284B MoE / 13B 激活 RLM）与 `sabicap/sabi-noema-1.5`（313 likes / 1,593 下载，Qwen3.8-27B 微调刚过门槛）先观察；`facebook/DeFormer`（227 likes / 0 下载，CC-BY-NC）、`KingNish/Chotu-TTS-v0.3`（262 likes / 1,209 下载）未达门槛；`nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4`、`nvidia/Qwen4-35B-A3B-NVFP4`、`unsloth/*`、`AtomicChat/*`、`ISTA-DASLab/*` 为量化 / GGUF / uncensored 衍生，`jesdga/Mistral-5-Nano-Basalt` 为库内 Basalt 引擎配套权重，`black-forest-labs/flux-3-image-klein-comfy`、`ideogram-ai/Ideogram-4.6-dev-Comfy` 为 Comfy 打包页，不重复收录；`DataifyResearch/Minimax-h3_Singularity_V3`（222 likes / 246k 下载、许可不明）未达门槛。
- **数据产物**：`data/meta.json` count 1840 → 1857、generated_at 2026-12-22；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1857，README 场景表更新为 460/196/437/350/120/104/212；`scripts/build.py` APP_VERSION 0.18.0 → 0.18.1；`validate_data.py`、`sync_docs.py --check` 通过；构建 `built 1857 entries -> dist/ (3792 files)`，`entries.json` / `entries-lite.json` 的 version 0.18.1、count 1857、generated_at 2026-12-22；17 条新摘要长度 223–249 字。

# 2026-12-22 · v0.18.0 · 前端 UI/UX 实测改版

- **实测方式**：以真人浏览器节奏逐页走查线上 v0.17.16（1920×993 桌面 + 390px 窄屏 CDP 模拟），覆盖首页 hero / 统计条 / 搜索 / 类型·二级·场景·硬指标筛选 / 排序 / 渐进加载 / 空态 / 清除筛选 / 回到顶部、3 条不同类型详情页（GitHub Agent、HF 评测基准、生成媒体）、`/stats/`、`/about/`、404、深浅色与中英切换；截图存 `docs/ui-audit-1222-*.png`。走查全程无控制台报错、无 404 静态资源。
- **问题清单（按优先级）**：
  - **P0-1 空态 / 筛选后残留对比按钮裸露**：`update()` 只隐藏 `.card` 锚点，`.card-wrap` 内的 `.cmp-toggle` 兄弟节点未隐藏，实测 230 个「＋」按钮漂浮在空列表区（证据 `ui-audit-1222-empty.png`）。
  - **P0-2 卡片长摘要无截断**：v0.17.16 起卡片展示完整 150–250 字摘要，`.summary` 未做行数收敛，实测卡片高 314–376px（均值 320px），三列下列表冗长、扫读效率低（证据 `ui-audit-1222-home.png`）。
  - **P1-1 桌面 hero 右侧 320px 死区**：`.hero` 保留 `padding-right:320px` 与未使用的 `.hero-art` 规则，模板并无对应元素，右侧留白浪费。
  - **P1-2 非目录页头部搜索失效**：`/about/`、`/stats/`、404、详情页输入头部搜索框无反应（URL 不变），而 404 文案引导「点上面的搜索框」，自相矛盾。
  - **P1-3 详情页主 CTA 重复**：主区 `.entry-cta` 与侧栏 `.spec-actions` 各渲染一个相同的「打开仓库 / 模型卡」主按钮（证据 `ui-audit-1222-entry-langgraph.png`、`ui-audit-1222-entry-mmlu.png`）。
  - **P2-1** CSS 选择器笔误 `.chip on,.chip.on`（`.chip on` 为非法选择器，属脏规则）。
  - **P2-2** CRT 扫描线覆层常开，`prefers-reduced-motion` 下未关闭。
  - **P2-3** 移动端侧栏类型列表与筛选抽屉重复提供类型入口（记录在案，本轮未改）。
- **落地改动**：
  1. **修复空态残留按钮**：`assets/app.js` 渲染更新时，不可见条目隐藏整个 `.card-wrap`（含对比开关），重新可见时复位；SSR 与 JS 动态卡片走同一套逻辑。
  2. **卡片摘要 5 行收敛**：`assets/style.css` `.card .summary` 加 `-webkit-line-clamp:5` 与溢出隐藏，列表卡片高度更整齐、首屏可见更多条目；完整 150–250 字摘要仍在详情页 `.dsum` 完整展示。
  3. **移除 hero 死区**：删除 `.hero` 的 `padding-right:320px / min-height:150px` 与未使用的 `.hero-art` 规则及媒体查询残留，hero 占满内容宽度。
  4. **非目录页搜索可跳转**：`assets/app.js` 为无网格页面的头部搜索框绑定回车，跳转 `/?q=<词>`，404 引导成立。
  5. **详情页 CTA 去重**：`site/templates/entry.html` 侧栏不再重复渲染主「打开仓库 / 模型卡」按钮，仅保留「模型 · 无权重入口」时的 HF 搜索辅助链接；主入口以主区 `.entry-cta` 为准。
  6. **可访问性与打磨**：修复 `.chip.on` 选择器笔误；`prefers-reduced-motion` 下关闭 CRT 覆层；筛选计数徽标在有激活条件时点亮（`.on` 态）；既有焦点环、`aria-pressed`、`aria-live` 逻辑保留。对比度复核：深色 dim 5.9:1、浅色 dim 6.6:1，均过 WCAG AA（4.5:1）。
- **影响文件**：`assets/app.js`、`assets/style.css`、`site/templates/entry.html`、`scripts/build.py`（版本号）、`docs/CHANGELOG.md`；未改任何 `data/*.json`、`scripts/taxonomy.py`、`/api/*`、`entries.json` / `entries-lite.json` 字段口径。
- **数据口径不变**：仍为 1840 条 / 8 类型 / 43 二级 / 7 场景；v15 的 Harness / ADE / 编排架构三分与 v15.2 默认星数排序保持不变；无条目增删、无分类调整。
- **校验与产物**：`validate_data.py`、`sync_docs.py --check`、`BASE_PATH=/awesome-ai SITE_URL=https://lawson2019.github.io python3 scripts/build.py` 均通过；`entries.json` / `entries-lite.json` 的 version 0.18.0、count 1840、generated_at 2026-12-22（构建输出见下条日报）。

# 2026-12-22 · v0.17.16 · 全站移除「已知的坑」，全量扩写 1840 条项目介绍

- **为什么做**：原 `notes` 只写限制与槽点，信息面偏窄；改为每条 150–250 字客观项目介绍，讲清定位、核心能力与使用场景，许可、部署形态、文档语言等硬信息继续留在规格字段。
- **数据改写**：14 个 `data/*.json` 共 1840 条全部重写 `summary` 并删除 `notes` 字段；无条目增删、无分类调整，仍为 1840 条 / 8 类型 / 43 二级 / 7 场景，类型归属 1903 / 二级 1955 / 场景 1861、多归属 128（7.0%）均不变。新摘要长度实测 150–250 字（最短 150、平均 185.7、最长 250）。`artexpot` 与 `inference-optimisation-skill` 原摘要含旧口径措辞，已人工改写为中性客观说明。
- **生成口径**：保留原摘要中已核验的事实，补充分类定位（type/sub 对应能力）、标签特征、部署形态与文档语言、使用场景；规则确定性生成，不引入未经核验的外部事实，不用「强大」「领先」等空泛形容。
- **全站清理**：`entry.html` 删除 notes 块；卡片摘要取消 2 行截断、完整展示 150–250 字介绍并提高卡片高度预估；`index.html`、`base.html`、`about.html`、`README.md` 的 meta description 与文案全部移除「已知的坑」，改为 150–250 字项目介绍；`assets/app.js` 移除 notes 数据字段、搜索拼接、对比视图行与相关 i18n，`scripts/assign_scene.py` 不再读取 notes；`README`、`CONTRIBUTING`、Issue 模板、`docs/data-license.md`、`docs/community.md`、`docs/daily-runbook.md`、growth 材料与 banner 文案同步更新。
- **接口口径**：`/api/entries/{id}.json`、`/api/by-type|by-sub|by-scene/*.json`、`/data/entries.json` 与 `/data/entries-lite.json` 全部不再包含 `notes`；`/api/search-index.json` 字段不变（本就无 notes，`summary` 现在是 150–250 字扩写版）；`/api/index.json` 的 description / caveats / field_notes 与 `/llms.txt` 更新为 summary + 规格字段口径。
- **校验与版本**：`scripts/validate_data.py` 新增「禁止 `notes`」与「`summary` 必须 150–250 字」两项校验；`scripts/sync_docs.py` 的 about 英文计数匹配更新为 `the 1,840 entries include`；`scripts/build.py` 的 `APP_VERSION` 0.17.15 → 0.17.16。
- **数据产物**：构建 `built 1840 entries -> dist/ (3758 files)`；`entries.json` / `entries-lite.json` 的 version 0.17.16、count 1840、generated_at 2026-12-21（沿用最新 main 的 meta 快照日期）；`validate_data.py`、`sync_docs.py --check`、构建均通过。

# 2026-12-21 · v0.17.15 · 面向 Agent 的静态检索接口（API + llms.txt）

- **为什么做**：让外部 Agent / LLM 能快速从站点检索条目，而不是抓 HTML 或把 2.3 MB 的 `entries.json` 整个塞进上下文；所有接口仍是 GitHub Pages 上的静态 JSON，带 CORS `*`，零后端、无需 Key。
- **新增产物**：
  - `dist/llms.txt`：给 LLM / Agent 的端点目录、推荐检索流程、全部分类 / 场景链接、字段口径与限制。
  - `dist/api/index.json`：机器目录（约 14 KB），含版本 / 日期 / 计数、端点模板、字段说明（`field_notes`）、搜索索引字段、8 类型（含 43 二级的 slug、计数、分片 URL）与 7 场景。
  - `dist/api/search-index.json`：精简全量检索索引（`id/name/zh/repo/type/sub/scene/types/scenes/tags/summary/source/stars/likes/downloads/updated/lic_norm/lic_cat/host/doclang/fresh/hist_ref`），默认按星数 / likes 降序；不含 `notes`，候选确认后再取单条详情。
  - `dist/api/by-type/<slug>.json`（8 个）、`dist/api/by-sub/<type_slug>/<sub_slug>.json`（43 个）、`dist/api/by-scene/<slug>.json`（7 个）：分类 / 场景分片，使用 `entries-lite` 字段（含 `notes`）。
  - `dist/api/entries/<id>.json`（1840 个）：单条完整详情（含 `notes`、`license`、`repo_url`、`alts` 等）。
- **检索流程（写入 `llms.txt` 与 `api/index.json`）**：先读 `llms.txt` 或 `api/index.json` → 按分类拉分片，或拉一次 `search-index.json` 本地匹配 → 对 3–8 条候选调用 `api/entries/{id}.json`；避免把 `data/entries.json` 直接灌进上下文。
- **分类与数据**：无条目增删、无分类调整、无 `scripts/taxonomy.py` 变更；仍为 1840 条 / 8 类型 / 43 二级 / 7 场景；分类分片按归属计数（与站点筛选、统计同口径），一条多归属条目可出现在多个分片。
- **文档与版本**：`scripts/build.py` 的 `APP_VERSION` 0.17.14 → 0.17.15，并新增 slug 校验（类型 / 二级 / 场景必须与 `taxonomy.py` 完全一致、slug 不重复）与分片计数断言；`README.md`、`site/templates/about.html` 增加 Agent 接口入口说明；`/data/entries.json` 与 `/data/entries-lite.json` 继续保留兼容。
- **数据产物**：构建 `built 1840 entries -> dist/ (3758 files)`；新增 `llms.txt`、`api/index.json`、`api/search-index.json`、8 个类型分片、43 个二级分片、7 个场景分片与 1840 个单条详情文件；`validate_data.py`、`sync_docs.py --check` 通过。

# 2026-12-21 · v0.17.14 · 每日收录（1818 → 1840）

- **新增 22 条**：GitHub 12 条、HF 开放权重 10 条。GitHub：DwarfStar（推理与训练 / 推理引擎）、Project Maya（推理与训练 / 推理引擎）、GNM（生成媒体 / 3D 与数字人）、Cinetic Studio（工具与协议 / Skill，次归生成媒体 / 代码生成视频）、Blender Agent Skills（工具与协议 / Skill，次归生成媒体 / 3D 与数字人）、Anarlog（Agent / 个人助理）、OpenHack（评测与观测 / 安全与红队）、Claude-Red（工具与协议 / Skill，次归评测与观测 / 安全与红队）、Anatomy（工具与协议 / Skill，次归生成媒体 / 图像生成）、OpenAI Math（评测与观测 / 评测基准）、Gemini DemoLab（工具与协议 / Skill，次归场景编程开发）、earshot（工具与协议 / Skill，次归生成媒体 / 语音音频）。HF：GLM-5.3（模型 / LLM）、Qwen3.6-35B-A3B（模型 / 多模态模型）、Qwen3-Coder-Next（模型 / LLM）、Nemotron-Labs Cascade-3-30B-A3B（模型 / LLM）、GLM-OCR（模型 / 多模态模型）、LocateAnything-3B（模型 / 多模态模型）、VibeVoice-1.5B（生成媒体 / 语音音频）、BGE-small-en-v1.5（模型 / 嵌入与重排）、ms-marco-MiniLM-L6-v2（模型 / 嵌入与重排）、multilingual-e5-large（模型 / 嵌入与重排）。
- **分类口径**：DwarfStar 是面向少数 DeepSeek/GLM/Qwen 模型的窄口径本地推理引擎，Project Maya 按 GPU/RAM/NVMe 分层调度超大 MoE，二者落推理引擎、模型与部署；GNM 目前只开源头部统计模型与单目拟合栈，落 3D 与数字人、内容创作；Cinetic Studio 是编码 Agent 的动效设计技能包，Blender Agent Skills 是 Blender 无头操作技能包，二者主归 Skill、内容创作，次归代码生成视频 / 3D 与数字人；Anarlog 是本地优先会议记事本，落个人助理、工作与生活；OpenHack 是本地 AI 源码审计与沙箱渗透测试工具，落安全与红队、编程开发；Claude-Red 是红队 SKILL.md 集合，主归 Skill，次归安全与红队；Anatomy 是 SVG/WebGL 等距插画技能，主归 Skill、内容创作，次归图像生成；OpenAI Math 是模型产出数学手稿与 Lean 证明工件集，按研究数据落评测基准、研究与分析，不当作可运行软件库；Gemini DemoLab 是 Gemini 团队创意/前端/实验技能库，主归 Skill、内容创作，次归编程开发；earshot 是 CPU 程序化音效生成技能，主归 Skill、内容创作，次归语音音频。模型侧：GLM-5.3、Qwen3-Coder-Next、Nemotron Cascade 3 都主打编码与 Agent 任务，落 LLM、编程开发；Qwen3.6-35B-A3B 是原生多模态 MoE，落多模态模型、编程开发；GLM-OCR 与库内 DeepSeek-OCR 同落多模态模型、内容创作；LocateAnything-3B 是研究型视觉定位模型，落多模态模型、研究与分析；VibeVoice-1.5B 按语音合成落语音音频、内容创作；BGE-small、ms-marco-MiniLM-L6-v2、multilingual-e5-large 分别补轻量英文嵌入、英文 cross-encoder 精排、多语言嵌入缺口，均落嵌入与重排、研究与分析。全库仍为 8 类型 / 43 二级 / 7 场景，未改 `scripts/taxonomy.py`，无二级重命名、合并或迁移，无孤立标签。
- **现有条目调整**：本轮无现有条目分类、摘要或字段调整；v15 的 Harness / ADE / 编排架构三分与 v15.2 默认星数排序保持不变。
- **数据口径**：条目 1818 → 1840；类型归属 1876 → 1903，二级 1928 → 1955，场景 1838 → 1861；多归属 122 → 128 条（6.7% → 7.0%）。类型：模型 275→284、Agent 372→373、工具与协议 359→365、推理与训练 225→227、评测与观测 126→129、生成媒体 251→257，检索与知识 153、清单 115 不变。二级：LLM 104→107、多模态模型 91→94、嵌入与重排 23→26、个人助理 40→41、Skill 111→117、推理引擎 34→36、评测基准 35→36、安全与红队 36→38、图像生成 76→77、代码生成视频 11→12、语音音频 82→84、3D 与数字人 36→38。场景：编程开发 449→456、工作与生活 193→194、研究与分析 428→433、内容创作 336→344、模型与部署 209→211，学习与教学 120、数据与自动化 103 不变。
- **许可与门槛提示**：22 条全部达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录；GitHub 最低为 OpenHack 2,961 star、GNM 4,245 star、Project Maya 4,323 star；HF 全部 likes≥300，最低为 ms-marco-MiniLM-L6-v2 338 likes / 48,013,715 下载、Nemotron Cascade 3 449 likes / 4,868 下载、BGE-small 592 likes / 37,726,172 下载。MIT：DwarfStar、Project Maya（代码；模型权重随各自上游许可）、Cinetic Studio、Blender Agent Skills、Anarlog、Claude-Red、Anatomy、earshot、GLM-OCR（模型；排版流水线 PP-DocLayout-V3 为 Apache-2.0）、VibeVoice-1.5B、BGE-small-en-v1.5、multilingual-e5-large；Apache-2.0：GNM、OpenAI Math、Gemini DemoLab、Qwen3.6-35B-A3B、Qwen3-Coder-Next、ms-marco-MiniLM-L6-v2；OpenHack 为 AGPL-3.0。GLM-5.3 为自定义 GLM-5.3 License（非 MIT，年营收超 100 亿美元的 Model-as-a-Service 运营方商用前须通过 Z.AI 安全审查）；Nemotron-Labs Cascade-3 为 OpenMDW-1.1；LocateAnything-3B 为 NVIDIA License，仅限学术与非营利研究、禁止商用。已知限制：DwarfStar 不是通用 GGUF runner、仍为 beta；Project Maya 模型文件可达 75–470GB、需要高速 NVMe；GNM 尚无完整人体/全身生成；Anarlog 的 Windows/Linux 仍为 Beta；OpenHack 渗透测试仅支持 OpenAI/Morph 或兼容端点且需 Docker，本地 API Key 明文保存；Claude-Red 仅限授权测试；Anatomy 耗时较长且 3D 模式为 Beta；OpenAI Math 未形式化的结论可能有问题；GLM-5.3 权重约 755GB 且 reasoning_effort 默认 max；Qwen3.6-35B-A3B 默认 262K 上下文易 OOM；Qwen3-Coder-Next 仅支持非思考模式、BF16 权重约 159GB；Nemotron Cascade 3 需 vLLM≥0.25.1 且超长上下文吃显存；VibeVoice-1.5B 官方定位研究用途、仅中英文且只做语音；多语言 E5 必须加 `query:` / `passage:` 前缀且 512 token 截断；以上均写入 notes。
- **未收录**：`deepseek-ai/dsh-superagent-prototype`（25,632 star）延续 12-19 口径，官方明确为研究原型、非生产可用，继续观察；`EL4CTEO/fast-anything`（8,069 star）延续 12-18 / 12-19 口径，是通用性能分析 CLI，AI 关联仅在 MCP / Skill 插件；`openai/plugins`（12,442 star）延续 12-18 口径，无 LICENSE 且为 Codex 插件示例集合；`shanselman/gputaskman`（4,160 star）延续 12-19 口径，带 AI 解读的 GPU 任务管理器，AI 非主用途；`tangency-labs/solidcraft`（22,360 star）是参数化 CAD 应用，MCP / Agent 面板为内置附加能力，按通用应用非 AI 主线口径暂不收录；`Sandflow/dust-research-v1-9b`（425 likes / 3,570 下载）延续 12-19 口径，CC-BY-NC 且与库内 sand3d 同源，继续观察；`facebook/dinov3-vitl16-pretrain-lvd1689m`（3,649 likes / 585,242 下载）为较早视觉骨干且 HF 为 gated manual，延续非每日增量口径，暂不收录；`Ebony-Vinyl/dsh-our-free-model`（100,265 star）许可不明确且复用客户端登录态 / 额度池有 TOS 与安全风险；`browser-use/jev-ultrafast`（25,108 star）README 明确已并入 browser-use 的 ultrafast mode，原实验仓库不单列；`Zagitta/gpu-unlock`（24,419 star）无清晰许可且属启动级硬件解锁，风险偏高。HF 方面，`Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice`、`Tencent/Hunyuan3D-2`、`kyutai/pocket-tts` 对应 GitHub `QwenLM/Qwen3-TTS`、`Tencent-Hunyuan/Hunyuan3D-2`、`kyutai-labs/pocket-tts` 已在库，不重复收录；GGUF / 量化 / 合并 / uncensored 衍生、`Comfy-Org/*` 打包页与日期快照不重复收录。
- **数据产物**：`data/meta.json` count 1818 → 1840、generated_at 2026-12-21；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1840，README 场景表更新为 456/194/433/344/120/103/211；`scripts/build.py` APP_VERSION 0.17.13 → 0.17.14；构建 `built 1840 entries -> dist/ (1857 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.14、count 1840、generated_at 2026-12-21。

# 2026-12-20 · v0.17.13 · 每日收录（1801 → 1818）

- **新增 17 条**：GitHub 16 条、HF 开放权重 1 条。GitHub：SkillOpt（推理与训练 / 微调与对齐）、MFlashKV（推理与训练 / 推理引擎）、text-to-cad（工具与协议 / Skill，次归生成媒体 / 3D 与数字人）、video-shotcraft（工具与协议 / Skill，次归生成媒体 / 代码生成视频）、100x Engineer Skill（工具与协议 / Skill）、AutoRAG（检索与知识 / RAG 框架）、SQLBot（检索与知识 / RAG 框架）、SGLang-Omni（推理与训练 / 推理服务与部署）、XiaoZhi ESP32（Agent / 个人助理）、Osaurus（Agent / 个人助理）、Kimi K3 in C（推理与训练 / 推理引擎）、MOVA（生成媒体 / 视频生成，次归生成媒体 / 语音音频）、Memorilla（Agent / 记忆）、Text Embeddings Inference（推理与训练 / 推理服务与部署）、Jacobi（推理与训练 / 分布式与数据）、Kev（模型 / 端侧小模型）。HF：Muse Glimmer 1.5 30B（模型 / 多模态模型，次归模型 / 端侧小模型）。
- **分类口径**：SkillOpt 优化的是 Agent 的自然语言技能文档而非模型权重，按训练 / 后训练工具与 autoresearch 同落微调与对齐、研究与分析，不混进 Skill；MFlashKV 是 KV Cache 的 GPU 直连 NVMe/RoCE I/O 与 LRU 底座，落推理引擎、模型与部署；text-to-cad 是嵌入编码 Agent 的 CAD 技能包，主归 Skill、内容创作，次归 3D 与数字人；video-shotcraft 是用 Remotion 代码逐帧渲染产品宣传片的技能，主归 Skill、内容创作，次归代码生成视频；100x Engineer Skill 是要求形式化检查与独立复核的编码技能，落 Skill、编程开发；AutoRAG 是本地多源文件搜索 / RAG 引擎，SQLBot 是 RAG 驱动的 Text-to-SQL 智能问数系统，二者落 RAG 框架、研究与分析；SGLang-Omni 是多阶段 Omni 推理服务框架，TEI 是嵌入与重排推理服务，二者落推理服务与部署、模型与部署；XiaoZhi ESP32 是常驻语音助手固件，Osaurus 是 macOS 本地 Orchestrator + Agent 团队工作台，二者落个人助理、工作与生活；Kimi K3 in C 是 176KB C99 流式推理器，落推理引擎、模型与部署；MOVA 是同步视频+音频生成模型，主归视频生成、内容创作，次归语音音频；Memorilla 只做冻结 LLM 的潜语义记忆，落记忆、研究与分析；Jacobi 是 Rust + XLA/PJRT 训练框架，按训练框架落分布式与数据、模型与部署；Kev 是 0.8B–27B 决策模型家族，落端侧小模型、模型与部署；Muse Glimmer 1.5 是 Meta 30B 本地多模态模型，主归多模态模型，次归端侧小模型，场景模型与部署。全库仍为 8 类型 / 43 二级 / 7 场景，未改 `scripts/taxonomy.py`，无二级重命名、合并或迁移，无孤立标签。
- **现有条目调整**：按 GitHub 301 迁移同步 3 个已有条目的 repo 与 `data/meta.json` 键，不新增重复条目——`FunAudioLLM/CosyVoice` → `QwenAudio/CosyVoice`、`FunAudioLLM/SenseVoice` → `QwenAudio/SenseVoice`、`Giskard-AI/giskard` → `Giskard-AI/giskard-oss`；同步更新 3 条 notes 标明迁移，并在全库其它条目的 `alt` 中替换旧仓库名，避免替代项目链接失配。主分类、二级、场景均未改；v15 的 Harness / ADE / 编排架构三分与 v15.2 默认星数排序保持不变。
- **数据口径**：条目 1801 → 1818；类型归属 1857 → 1876，二级 1907 → 1928，场景 1821 → 1838；多归属 118 → 122 条（6.6% → 6.7%）。类型：模型 273→275、Agent 369→372、工具与协议 356→359、检索与知识 151→153、推理与训练 219→225、生成媒体 248→251，评测与观测 126、清单 115 不变。二级：多模态模型 90→91、端侧小模型 17→19、个人助理 38→40、记忆 18→19、Skill 108→111、RAG 框架 45→47、推理引擎 32→34、推理服务与部署 34→36、微调与对齐 48→49、分布式与数据 38→39、视频生成 60→61、语音音频 81→82、代码生成视频 10→11、3D 与数字人 35→36。场景：编程开发 448→449、工作与生活 191→193、研究与分析 424→428、内容创作 333→336、模型与部署 202→209，学习与教学 120、数据与自动化 103 不变。
- **许可与门槛提示**：MIT：SkillOpt、MFlashKV、text-to-cad、100x Engineer Skill、XiaoZhi ESP32、Osaurus；Apache-2.0：AutoRAG、SGLang-Omni、Kimi K3 in C、MOVA、Memorilla、Text Embeddings Inference、Jacobi、video-shotcraft、Kev、Muse Glimmer 1.5 30B（HF 标签 apache-2.0，另有使用政策）；SQLBot 为 FIT2CLOUD Open Source License（GPLv3 基础 + 保留 logo/版权的附加限制，GitHub 未识别，商用需逐条核对）。17 条全部达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录；GitHub 最低为 MOVA 1,157 star、Memorilla 1,741 star、SGLang-Omni 2,283 star；HF Muse Glimmer 1.5 为 790 likes / 4,645 下载（12-10 发布的新模型）。SkillOpt 默认 WebUI 仅回环并在对外开放时强制认证；MFlashKV 激活 target 内核模块会接管所选 NVMe 控制器；XiaoZhi 需 ESP-IDF v6.0.1+；Osaurus 仅 macOS 15.5+ Apple Silicon；Kimi K3 in C 需 1.56TB 磁盘且约 26.5s/token；MOVA 8 秒 360p 在 H100 组件卸载需约 48GB VRAM + 66.7GB 内存；Kev 的 PyPI 名称与另一 ORM 冲突，27B 需 80GB GPU；TEI 不支持 Volta 且 GPU 需 CUDA 12.2+；video-shotcraft 依赖 Remotion（公司使用需按其许可付费）；Muse Glimmer 1.5 上游原生支持未落地，需按临时 GETTING_STARTED 运行且不支持音频；以上均写入 notes。
- **未收录**：`anthropics/rattle`（21,029 star）是官方明确不维护、安全未审计的研究预览，且偏向形式化验证语言而非直接 AI 工具，暂不收录；`BloopAI/vibe-kanban`（29,054 star）仓库公告已停止维护并建议迁移，不新增；`QwenLM/Qwen-SVG`（3,517 star）仓库只有 README 与技术报告 PDF，无代码或权重页，按口径过滤；`Jakeschincariol/youtube-agent-skill`（10,684 star）最后提交停在 2026-09-16，先观察；`nexu-io/openmotion`（20,376 star）、`openfilm/openfilm`（10,930 star）与库内 OpenMontage / Hyperframes 及当日新增的 video-shotcraft 定位重叠，暂不重复展开；`PopostAI/popost`（6,131 star）与视频复刻类重叠且许可待核；`qybaihe/bla`（9,012 star）的反逆向防御效果主要来自自报的模型化 token 放大估算，证据有限，先观察；`mrexodia/ida-pro-mcp`（13,810 star）已在 README 推荐官方 Hex-Rays IDA MCP Server，库内也有官方 `HexRaysSA/ida-mcp`，不重复收录；`confident-ai/deepteam`（3,168 star）已并入库内 DeepEval 并计划停止独立版本，不另列；`IvanMurzak/Unity-MCP`（4,874 star）与库内 CoplayDev/unity-mcp 重叠，`xpzouying/xiaohongshu-mcp`（17,802 star）与库内 rednote-mcp 平台重叠，均先观察。HF：`Sentinel7/h3`（3,143 likes / 0 下载）无许可且来源与用途不清；`kyutai/pocket-tts` 对应 GitHub `kyutai-labs/pocket-tts` 已在库；`amazon/chronos-2`（524 likes）与 `google/medgemma-2-E4B-it`（gated 医疗）延续观察；`circlestone-labs/Anima`（2,779 likes）与 `facebook/dinov3-*`（3,583 likes）属较早模型，非本轮每日增量；`mistralai/NemoChonk-*` 已在库；GGUF / 量化 / abliterated 衍生、`Comfy-Org/*` 打包页、日期快照与已在库主版本不重复收录。
- **数据产物**：`data/meta.json` count 1801 → 1818、generated_at 2026-12-20；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1818，README 场景表更新为 449/193/428/336/120/103/209；构建 `built 1818 entries -> dist/ (1835 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.13、count 1818、generated_at 2026-12-20。

# 2026-12-19 · v0.17.12 · 每日收录（1783 → 1801）

- **新增 18 条**：GitHub 13 条、HF 开放权重 5 条。GitHub：OpenClaw（Agent / 个人助理）、GitHub Spec Kit（工具与协议 / Skill）、OpenSpec（工具与协议 / Skill）、PPT Master（工具与协议 / Skill）、Voicebox（生成媒体 / 语音音频）、Jane Street Agent Skills（工具与协议 / Skill）、Claude Cage（Agent / Agent Harness）、PentAGI（评测与观测 / 安全与红队）、OmO / oh-my-openagent（Agent / Agent Harness）、Agent Autoloop（Agent / 编码与开发 Agent）、Inference Optimisation Skill（工具与协议 / Skill）、Tela（推理与训练 / 推理引擎，次归生成媒体 / 视频生成）、h3-ncnn-vulkan（生成媒体 / 视频生成，次归推理与训练 / 端侧推理）。HF：Z-Image-Turbo（生成媒体 / 图像生成）、Qwen-Image-2.1（生成媒体 / 图像生成）、PersonaPlex 7B v1（生成媒体 / 语音音频）、FLiTo（生成媒体 / 3D 与数字人）、Loyal 6GB（模型 / 端侧小模型）。
- **分类口径**：OpenClaw 是本地优先、多渠道接入的个人助手平台，落个人助理、工作与生活，不按 Agent Harness 计；Claude Cage 是面向 Claude 的轻量 Debian 虚拟机沙箱，Oh My OpenAgent（OmO）是基于 pi 分支 senpi 的编码 Agent 运行时，二者按 NemoClaw / OpenHarness 先例落 Agent Harness、编程开发；Agent Autoloop 调度已登录的 CLI 编码 Agent 做事件驱动续跑与人工确认，按 sleepytoken / Orca 先例落编码与开发 Agent，不按编排架构计；GitHub Spec Kit 与 OpenSpec 都是规格驱动开发的命令 / Skill 工作流，落 Skill、编程开发；PPT Master 是嵌入 Agent 的原生 PPTX 工作流，与既有 PPT Skill 同落 Skill、工作与生活；Jane Street Agent Skills 目前只含苏格拉底导师技能，落 Skill、学习与教学；Inference Optimisation Skill 是本地 LLM 服务的测量与调优技能，落 Skill、模型与部署；PentAGI 是 Docker 内自主渗透测试多 Agent 系统，与 strix / Decepticon / shannon 同落安全与红队、模型与部署；Voicebox 是本地语音工作室，落语音音频、内容创作；Tela 是裸金属 C++/CUDA 媒体推理引擎，主归推理引擎、场景内容创作，次归视频生成；h3-ncnn-vulkan 是 MiniMax-H3 的 ncnn Vulkan 端侧实现，主归视频生成、场景内容创作，次归端侧推理；Z-Image-Turbo 与 Qwen-Image-2.1 落图像生成、内容创作；PersonaPlex 7B 是全双工语音到语音模型，落语音音频、内容创作；FLiTo 是 Apple 的单图转 3D 高斯模型，落 3D 与数字人、内容创作；Loyal 6GB 是 27B 三元权重本地模型，与 Ternary Bonsai 同落模型 / 端侧小模型、场景模型与部署。全库仍为 8 类型 / 43 二级 / 7 场景，未改 `scripts/taxonomy.py`，无二级重命名、合并或迁移，无孤立标签。
- **现有条目调整**：本轮无现有条目分类、摘要或字段调整；v15 的 Harness / ADE / 编排架构三分与 v15.2 默认星数排序保持不变。
- **数据口径**：条目 1783 → 1801；类型归属 1837 → 1857，二级 1877 → 1907，场景 1803 → 1821；多归属 116 → 118 条（6.5% → 6.6%）。类型：Agent 365→369、工具与协议 351→356、推理与训练 217→219、模型 272→273、生成媒体 241→248、评测与观测 125→126，检索与知识 151、清单 115 不变。二级：Agent Harness 25→27、个人助理 37→38、编码与开发 Agent 75→76、Skill 103→108、推理引擎 31→32、端侧推理 37→38、端侧小模型 16→17、3D 与数字人 34→35、图像生成 74→76、视频生成 58→60、语音音频 79→81、安全与红队 35→36。场景：编程开发 443→448、工作与生活 189→191、内容创作 326→333、学习与教学 119→120、模型与部署 199→202，研究与分析 424、数据与自动化 103 不变。
- **许可与门槛提示**：MIT：OpenClaw、GitHub Spec Kit、OpenSpec、PPT Master、Jane Street Agent Skills、PentAGI、Agent Autoloop、Inference Optimisation Skill；Claude Cage 核心 MIT、随附 Mihomo 为 GPL-3.0；Voicebox 代码 MIT 但引擎权重各自许可（OmniVoice 权重 CC-BY-NC，TADA 为 Llama 3.2 Community License）；h3-ncnn-vulkan 与 Z-Image-Turbo 为 Apache-2.0，Loyal 6GB 为 Apache-2.0。Tela 为 BUSL-1.1（附加使用授权仅覆盖个人 / 学术 / 总财务低于 100 万美元等场景，托管或更大商用需授权，GitHub 未识别）；OmO 为 Sustainable Use License 1.0（源码可见、仅内部业务 / 非商业 / 个人使用，不属于 OSI 开源）；Qwen-Image-2.1 为 Qwen Research License Agreement（非商用研究 / 评估）；PersonaPlex 7B 权重为 NVIDIA Open Model License、代码 MIT、基础 Moshi 为 CC-BY-4.0，HF 为 gated；FLiTo 权重为 Apple Machine Learning Research Model License（仅非商业科研 / 学术，默认背景去除器 BRIA RMBG-2.0 也仅非商用），代码在独立仓库 apple-aiml-research/ml-flito。18 条全部达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录；GitHub 最低为 Tela 2,459 star、h3-ncnn-vulkan 2,642 star、Inference Optimisation Skill 3,471 star；HF 最低为 FLiTo 430 likes / 0 下载（12 月 14 日刚发布，下载尚未起量）、Loyal 6GB 495 likes / 147,378 下载、PersonaPlex 3,082 likes / 311,059 下载，Z-Image-Turbo 5,423 likes / 842,907 下载、Qwen-Image-2.1 3,831 likes / 340,445 下载。OpenClaw 需 Node 24.16+、pnpm workspace 不能根目录 npm install；PPT Master 需 Python 3.10–3.14 与 Pandoc；Voicebox 的 Intel Arc 仅源码构建；Loyal 6GB 是仍在训练的首个 checkpoint 且需指定提交的 llama.cpp 补丁；Tela 为 beta 且部分权重需在 HF 接受许可；PersonaPlex 仅英语；以上均写入 notes。
- **未收录**：`Twigpine/openclaude`（34,833 star）的 LICENSE 只能确认修改部分为 MIT，并明确衍生自 Anthropic 专有 Claude Code CLI，许可边界不清晰，暂不收录；`deepseek-ai/dsh-superagent-prototype`（25,608 star）仍是研究原型，延续 12-13 口径；`expo/exact`（6,330 star）、`vercel-labs/ui`（9,140 star）、`anomalyco/tear`（2,065 star）、`EL4CTEO/fast-anything`（7,783 star）是通用应用 / UI / 测试 / 性能工具，AI 不是主用途，延续此前口径；`haydenschmitty/floorplan`（8,486 star）与现有代码地图 / 代码理解 Skill 重叠，先观察；`modelflare-ai/AnyModelBot`（5,398 star）是本地多 Bot 助理，与 OpenClaw / nanobot / CowAgent 定位重叠，先观察；`t8y2/motty`（4,803 star）是带 AI 助手的通用 SSH 终端，`shanselman/gputaskman`（4,148 star）是带 AI 解读的 GPU 任务管理器，AI 不是主用途；`JosssphZhou/poki`（2,773 star）是 iPhone Agent App，与库内移动端 Agent 重叠且先观察；HF：`google/medgemma-2-E4B-it`（1,036 likes / 约 1.9 万下载）为 gated 医疗模型，许可与用途需单独评估，延续 12-16 / 12-17 观察；`thinkingmachines/Inkling-2-Mini-Base` 是同一项目的基础 checkpoints，不重复收录；`Sandflow/dust-research-v1-9b`（323 likes / 2,291 下载）为 CC-BY-NC 且与库内 sand3d 同源，先观察；`LoyalAI/*` 以外的 GGUF / 量化 / abliterated 衍生、`Comfy-Org/*` 打包页、`deepseek-ai/DeepSeek-V4.1-Flash-1017` 等日期快照与 `Qwen/Qwen-Image` 已在库的主版本均不重复收录。
- **数据产物**：`data/meta.json` count 1783 → 1801、generated_at 2026-12-19；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1801，README 场景表更新为 448/191/424/333/120/103/202；构建 `built 1801 entries -> dist/`，`entries.json` / `entries-lite.json` 的 version 0.17.12、count 1801、generated_at 2026-12-19。

# 2026-12-18 · v0.17.11 · 每日收录（1773 → 1783）

- **新增 10 条**：GitHub 6 条、HF 开放权重 4 条。GitHub：autoresearch（推理与训练 / 微调与对齐）、Gemini API Skills（工具与协议 / Skill）、Papercraft（工具与协议 / Skill）、banana3-25d-parallax（工具与协议 / Skill）、Opensky（工具与协议 / 电脑操作）、Siri 大模型（推理与训练 / API 网关与路由）。HF：Mistral 5 Nano Preview（模型 / LLM）、Mistral 5 Flash Preview（模型 / LLM）、ZAYA1.5-8B-Diffusion（模型 / LLM）、Fish Audio Realtime1-Mini-Thinker（模型 / 多模态模型）。
- **分类口径**：autoresearch 是给 Agent 的单卡 nanochat 自主训练实验框架，按训练 / 后训练工具落「微调与对齐」，场景研究与分析；Gemini API Skills 是 Gemini API 官方技能库，落 Skill、场景编程开发；Papercraft 与 banana3-25d-parallax 是视觉生成类 Agent Skill，落 Skill、场景内容创作；Opensky 是跨平台语音桌面操作 Agent，按 Freefall / DeskDive 先例落电脑操作、场景数据与自动化；Siri 大模型不改模型本身，而是拦截并改写 Siri 请求路由到自配模型商，落 API 网关与路由、场景工作与生活；两款 Mistral 5 是开放权重 LLM 预览，落 LLM、场景研究与分析；ZAYA1.5 是扩散解码 LLM，落 LLM、场景编程开发；Fish Audio Realtime1-Mini-Thinker 是语音输入全双工推理模型，落多模态模型、场景内容创作。全库仍为 8 类型 / 43 二级 / 7 场景，未改 `scripts/taxonomy.py`，无二级重命名、合并或迁移，无孤立标签。
- **现有条目调整**：本轮无现有条目分类或字段调整；v15 的 Harness / ADE / 编排架构三分与 v15.2 默认星数排序保持不变。
- **数据口径**：条目 1773 → 1783；类型归属 1827 → 1837，二级 1877 → 1887，场景 1793 → 1803；多归属 116 条（6.5%）不变。类型：模型 268→272、工具与协议 347→351、推理与训练 215→217，Agent 365、检索与知识 151、评测与观测 125、生成媒体 241、清单 115 不变。二级：LLM 101→104、多模态模型 89→90、Skill 100→103、电脑操作 38→39、API 网关与路由 35→36、微调与对齐 47→48。场景：编程开发 441→443、工作与生活 188→189、研究与分析 421→424、内容创作 323→326、数据与自动化 102→103，学习与教学 119、模型与部署 199 不变。
- **许可与门槛提示**：MIT：Papercraft、banana3-25d-parallax、Opensky、Siri 大模型；Apache-2.0：Gemini API Skills、ZAYA1.5-8B-Diffusion；karpathy/autoresearch 未提供 LICENSE（GitHub 标 not specified，默认版权保留，不能直接商用 / 再分发）。Mistral 5 Nano Preview 与 Flash Preview 为 Mistral 5 Ecosystem Open-Weight License（修改版 MIT，MaaS 或年收入超 10 亿美元需另签商业许可，非标准 OSI 许可）；Fish Audio Realtime1-Mini-Thinker 为 Fish Audio Community License 1.1（研究与非商用免费，商业与托管有限制）。10 条均达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录；GitHub 最低为 banana3-25d-parallax 1,337 star、Siri 大模型 1,555 star；HF 为 ZAYA 312 likes / 3,673 下载、Mistral 5 Flash 322 likes / 0 下载、Fish 330 likes / 1,418 下载、Mistral 5 Nano 805 likes / 0 下载（Mistral 两个 Preview 刚发布，下载尚未起量）。autoresearch 最后代码提交为 2026-03-26，但 10.2 万 star 与单卡自主研究范式有明确参考价值，仍收录并在 notes 标明非持续维护产品；两个 Mistral Preview 与 Fish 的预览 / 生态组件限制、Opensky 的 Linux / 本地语音限制、Siri 大模型需 MITM 等均写入 notes。
- **未收录**：`openai/plugins`（1.1 万 star）无 LICENSE 且为 Codex 插件示例集合；`forcedotcom/sf-skills`（1,758 star）是 Salesforce 厂商技能目录，沿用 12-17 口径；`EL4CTEO/fast-anything`（7,783 star）是通用性能分析 CLI，AI 关联仅在 MCP / Skill 插件，按 `anomalyco/tear` 先例不收录；`commaai/openpilot`（6.5 万 star）属自动驾驶 / 机器人 OS，不属 AI 工具索引主线；`clipy-recorder/clipy`（4,017 star）是通用录屏工具，`Zaneris/passenger`（2,156 star）是通用 C# IDE；`codeWithNitish01/OpenUltron`（1,232 star）的 Pilot 只录过 Calculator 演示，与 Freefall / Opensky 重叠；`nexu-io/opentv`（1,044 star）短剧 / 漫剧工作台与库内 toonflow / ArcReel / ViMax 重叠且刚过门槛，先观察；`cayden970207/nb3-pixel-character-craft`（1,067 star）与 Papercraft / banana3-25d-parallax 同为视觉 Skill 且许可未被 GitHub 识别；`anomalyco/baku`（1,053 star）与 Sculta / Rust Blender MCP 重叠；`zhenbai123/GPT-code-video-skills`（1,074 star）以 662 个技能目录为主体，延续观察；`huizhi-ai/AI-IAM`（450 star）未达门槛，记入观察。HF 的 GGUF / 量化 / abliterated 衍生、`Comfy-Org/*` 打包页与日期快照不重复收录；`Zyphra/ZAYA1.5-8B-Diffusion` 与 `fishaudio/realtime1-mini-thinker` 从 12-17 的 280 likes 升至 312 / 330 likes，本轮收录。
- **数据产物**：`data/meta.json` count 1773 → 1783、generated_at 2026-12-18（保留当日快照值）；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1783，README 场景表更新为 443/189/424/326/119/103/199；构建 `built 1783 entries -> dist/ (1800 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.11、count 1783、generated_at 2026-12-18。

# 2026-12-17 · v0.17.10 · 每日收录（1749 → 1773）

- **新增 24 条**：GitHub 20 条、HF 开放权重 4 条。GitHub：Freefall（工具与协议 / 电脑操作）、DeskDive（工具与协议 / 电脑操作）、All Uncensored AI（推理与训练 / 端侧推理）、Keystone（推理与训练 / 推理服务与部署）、sleepytoken（Agent / 编码与开发 Agent）、ibelick Skills（工具与协议 / Skill）、pixelcore（工具与协议 / Skill）、Explainer Video（工具与协议 / Skill，次归生成媒体 / 代码生成视频）、P-Accept（工具与协议 / Skill）、Rust Blender MCP（工具与协议 / MCP 服务）、nanolize（工具与协议 / MCP 开发与生态）、fastsh（工具与协议 / MCP 服务）、Dictator for Windows（Agent / 个人助理）、Clara（Agent / 编排架构）、MiniMax Code（Agent / Agent Harness）、Omega（Agent / 编排架构）、Grad（推理与训练 / 微调与对齐）、ArtexPot（评测与观测 / 安全与红队）、Kronos（模型 / LLM）、Ontology Anything（检索与知识 / GraphRAG）。HF：Dexter-1 0.8B（模型 / 多模态模型）、Theta-3B（模型 / 嵌入与重排）、Swift Qwen4-35B-A3B（模型 / LLM）、Grog3D（生成媒体 / 3D 与数字人）。
- **分类口径**：Freefall 与 DeskDive 都是语音 / 截屏驱动的桌面操作代理（分别面向 macOS 与 Rust 跨平台），与 cua、gemini-computer-use 同口径落「工具与协议 / 电脑操作」，场景数据与自动化；All Uncensored AI 是本地模型选型与装机 CLI，与 llmfit 同口径落端侧推理，场景模型与部署；Keystone 是给 UniFi Protect 做本地视觉推理的部署服务，落推理服务与部署，场景工作与生活；sleepytoken 调度多个编码 Agent 夜间用额度，按 Orca 先例落编码与开发 Agent，不按编排架构计；ibelick Skills、pixelcore、P-Accept 都是 Agent Skill，Explainer Video 同属 Skill 并以次归属挂「生成媒体 / 代码生成视频」；Rust Blender MCP 与 fastsh 落 MCP 服务，nanolize 是给编码 Agent 的插件 + MCP 工具链，落 MCP 开发与生态；Dictator for Windows 是 Windows 桌面个人助理；Clara 是给编码 Agent 团队的项目管理板与项目图谱，按 paperclip 先例落编排架构；MiniMax Code 是 MiniMax 开源的终端编码 Agent 与本地运行时（TUI / CLI / SDK / ACP / Bunny 协调者），落 Agent Harness，不按 ADE 或编排架构计；Omega 是长时运行多 Agent 框架，落编排架构；Grad 是后训练栈，落微调与对齐；ArtexPot 是给渗透 Agent 的蜜罐靶场，落安全与红队，场景研究与分析；Kronos 是金融 K 线时序基础模型，按 decoder-only 基础模型落 LLM，场景研究与分析；Ontology Anything 是把多模态数据转成带出处的本体 / 知识图谱的 Rust 微服务，落 GraphRAG，场景研究与分析；Theta-3B 把模型权重编码进嵌入空间，落嵌入与重排，场景研究与分析；Dexter-1 是 0.8B 电脑操作 VLA 模型，落多模态模型、场景数据与自动化；Grog3D 落 3D 与数字人、内容创作；Swift Qwen4 是 Qwen4 的后训练衍生模型，落 LLM、场景编程开发。
- **现有条目调整**：刷新 `audio-cpp`（0xShug0/audio.cpp，推理与训练 / 推理引擎）——摘要与标签更新为当前规模：171 个模型家族 / 268+ 变体、TTS / ASR / 音乐生成 / 声音克隆 / 变声 / 分离，跨 Windows / Linux / macOS 与 CPU / CUDA / ROCm / Vulkan / Metal / WebGPU；notes 补充了模型权重各自沿用原发布许可、Windows CUDA 包需解压 cudart、HIP / ANE / 部分 WebGPU 仍属实验三条。id、repo、二级、场景不变。全库仍为 8 类型 / 43 二级 / 7 场景，未改 `scripts/taxonomy.py`，无二级重命名、合并或迁移，无孤立标签。
- **数据口径**：条目 1749 → 1773；类型归属 1802 → 1827，二级 1852 → 1877，场景 1769 → 1793；多归属 115 → 116 条（6.5%）。类型：模型 264→268、Agent 360→365、工具与协议 338→347、检索与知识 150→151、推理与训练 212→215、评测与观测 124→125、生成媒体 239→241；清单 115 不变。场景：编程开发 433→441、工作与生活 186→188、研究与分析 416→421、内容创作 319→323、数据与自动化 99→102、模型与部署 197→199，学习与教学 119 不变。重点二级归属：LLM 99→101、多模态模型 88→89、嵌入与重排 22→23、编排架构 73→75、Agent Harness 24→25、个人助理 36→37、编码与开发 Agent 74→75、MCP 服务 94→96、MCP 开发与生态 50→51、Skill 96→100、电脑操作 36→38、推理服务与部署 33→34、端侧推理 36→37、微调与对齐 46→47、安全与红队 34→35、GraphRAG 31→32、代码生成视频 9→10、3D 与数字人 33→34。
- **许可与门槛提示**：MIT：Freefall、All Uncensored AI、sleepytoken、ibelick Skills、pixelcore、Explainer Video、P-Accept、MiniMax Code、Grad、fastsh、Kronos；Apache-2.0：DeskDive（MIT OR Apache-2.0 双许可，GitHub 识别为 Apache-2.0）、Rust Blender MCP、nanolize、Dictator for Windows、Clara、Omega、Ontology Anything，HF 的 Dexter-1 0.8B 与 Swift Qwen4-35B-A3B 同为 Apache-2.0；Theta-3B 为 MIT。ArtexPot 为 PolyForm Noncommercial 1.0.0（非商用，GitHub 识别为 Other），Grog3D 权重为 FAIR Noncommercial Research License（非商用），均写入 notes。24 条全部达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录：GitHub 最低为 Clara 1,053 star、Ontology Anything 1,088 star、DeskDive 1,169 star；HF 最低为 Grog3D 462 likes / 862 下载、Theta-3B 568 likes / 4,538 下载、Dexter-1 569 likes / 2,962 下载、Swift Qwen4 632 likes / 4,901 下载。
- **未收录**：`openai/plugins`（10,095 star）无 LICENSE（spdxId 缺失）且是 Codex 插件示例集合，与 12-15 的 `openai/skills` 同口径不收录；`shanraisshan/claude-code-best-practice`（7.1 万 star，MIT）是 Claude Code 最佳实践与提示词合集，属教程 / 清单不是工具；`jamwithai/production-agentic-rag-course`（1.09 万 star）与 `datawhalechina/how-agentic`（1,833 star）是课程 / 教程；`anomalyco/tear`（1,961 star）是通用确定性测试工具，AI 关联仅在一份 SKILL.md；`zhenbai123/GPT-code-video-skills`（1,011 star）以收录 662 个工具为主体、刚过门槛，先观察；`koala73/worldmonitor`（9.5 万 star）、`PurpleDoubleD/locally-uncensored`（9,630 star）、`forcedotcom/sf-skills`（1,722 star）、`mrnote-ai/MRNote`、`DimitriFourny/vibeOS`、`RitOnchain/awesome-free-ai-apis`、`51bodila/awesome-chatgpt-trading`、`sol1560/Captae`、`gary23w/f-ck_data_brokers`、`horizon-rust/horizon`、`danieldaeschle/rusty-teams`、`twobirdsfly/Hentai-Park` 以及 `aquasecurity/trivy`、`gofiber/fiber`、`Zaneris/passenger`、`ArnasDon/wacrm` 沿用此前口径或不属 AI。HF：`audio-cpp/audio.cpp-gguf` 对应的 `0xShug0/audio.cpp` 已在库（本次刷新该条目）；`BILGEM-AI/Bilge-embedding-1B`（315 likes）gated 且许可为 other；`Zyphra/ZAYA1.5-8B-Diffusion` 与 `fishaudio/realtime1-mini-thinker` 280 likes 未达 300；`amazon/chronos-2`（519 likes）是 2025 年 10 月发布的时序预测基础模型，属成熟老模型，记入观察；`unsloth/*`、`AtomicChat/*`、`SC117/*`、`ISTA-DASLab/*`、`strata-engine/*`、`jesdga/*`、`OpenUncensored/*`、`huihui-ai/*` 等 Qwen4-35B-A3B / DeepSeek-V4.1-Flash 的 GGUF、abliterated、uncensored 衍生，以及 `ideogram-ai/Ideogram-4.6-dev-Comfy`、`black-forest-labs/flux-3-image-klein-comfy`、`Comfy-Org/*` 打包页、`deepseek-ai/DeepSeek-V4.1-Flash-1017` 日期快照、`BILGEM-AI/Bilge-9B-base`、`thinkingmachines/Inkling-2-Mini-Base` 不重复收录。
- **数据产物**：`data/meta.json` count 1749 → 1773、generated_at 2026-12-17；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1773，README 场景表更新为 441/188/421/323/119/102/199；构建 `built 1773 entries -> dist/ (1790 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.10、count 1773、generated_at 2026-12-17。

# 2026-12-15 · v0.17.9 · 每日收录（1735 → 1749）

- **新增 14 条**：GitHub 12 条、HF 开放权重 2 条。GitHub：Pinky（Agent / 移动端 Agent）、Taku OS（Agent / 移动端 Agent）、Linger（Agent / 个人助理）、agentes.chat（Agent / 垂直与办公 Agent）、OpenGame（Agent / 垂直与办公 Agent）、Songe（推理与训练 / 微调与对齐）、Gufo（推理与训练 / 端侧推理）、Free Claude Code（推理与训练 / API 网关与路由）、Zword（工具与协议 / MCP 服务）、Mimvox（生成媒体 / 语音音频）、WePocketModel（模型 / 端侧小模型）、AI Safety HOT（清单 / 垂直清单）。HF：DeepSeek-V4.1-Flash-1214（模型 / 多模态模型）、Clef-2（模型 / 多模态模型）。
- **分类口径**：Pinky 是让 Agent 操作真机的 MCP 桥 + 手机 App，落移动端 Agent 而不是电脑操作；Taku OS 是把 Agent 做进系统层的 Android 发行版，也落移动端 Agent；Linger 是在本机常驻、带记忆与浏览器的个人 Agent，落个人助理；agentes.chat 是 Agent 作为成员参与的团队聊天，落垂直与办公 Agent，不按多智能体框架计；OpenGame 是游戏开发的垂直工作台，落垂直与办公 Agent，场景放内容创作；Songe 是挂在模型服务前的 LoRA 训练代理，落微调与对齐；Gufo 是单芯片单机推理引擎，落端侧推理而不是通用推理引擎；Free Claude Code 只做 harness 与 provider 之间的路由，落 API 网关与路由；Zword 的核心交付是 MCP server + CLI 的反编译能力，落 MCP 服务；Mimvox 输出克隆语音与译制配音，落语音音频；WePocketModel 是 2B/4B 端侧统一多模态，落端侧小模型；AI Safety HOT 是每日安全情报清单 + MCP，落垂直清单；DeepSeek-V4.1-Flash-1214 与 Clef-2 都是多模态，前者按编码 / 终端任务的主用途放编程开发，后者做 schema 决策放数据与自动化。8 类型 / 43 二级 / 7 场景口径不变，未改 `scripts/taxonomy.py`。
- **现有条目调整**：`Tencent/WeMM-Embedding` 更新为 12 月 8 日发布的 Omni 版内容——摘要补齐音频与带声轨视频、0.9B / 3B / 5B / 9B / 35B-A3B 五档与「全模态」标签，notes 增加采样率 / 帧率对齐、MoE 按激活专家估显存两条；id、repo、二级、场景不变。
- **数据口径**：条目 1735 → 1749；类型归属 1788 → 1802，二级 1838 → 1852，场景 1755 → 1769；多归属 115 条（6.6%）不变。类型：模型 261→264、Agent 355→360、推理与训练 209→212、工具与协议 337→338、生成媒体 238→239、清单 114→115，检索与知识 150、评测与观测 124 不变。重点二级归属：多模态模型 86→88、移动端 Agent 20→22、垂直与办公 Agent 50→52、个人助理 35→36、端侧小模型 15→16、微调与对齐 45→46、端侧推理 35→36、API 网关与路由 34→35、MCP 服务 93→94、语音音频 78→79、垂直清单 56→57。场景：编程开发 430→433、工作与生活 182→186、研究与分析 415→416、内容创作 317→319、数据与自动化 98→99、模型与部署 194→197，学习与教学 119 不变。
- **许可与门槛提示**：Pinky、Taku OS、agentes.chat、OpenGame、Songe、Gufo、Zword、WePocketModel 为 Apache-2.0；Free Claude Code 与 agentes.chat 为 AGPL-3.0；Linger 为修改版 Apache-2.0（对外托管、去 LOGO 要单独授权）；Mimvox 为自定义 Required Notice 许可（源码可见，商用需授权，不属于标准开源）；AI Safety HOT 文本为 CC BY-NC 4.0；DeepSeek 1214 为 MIT；Clef-2 为 Apache-2.0。14 条均达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录；GitHub 最低为 Taku OS 1,227 star、WePocketModel 1,294 star、Songe 1,336 star；HF 为 DeepSeek 1,996 likes / 0 下载（12 日发布，下载尚未起量）、Clef-2 327 likes / 1,537 下载。Taku OS 只验证 Pixel 9、Linger 的 125B 是量化后效果、Gufo 只支持 gfx1151、Free Claude Code 的免费额度依赖第三方条款、Mimvox 标注 early version、Clef-2 要专用加载脚本，以上均写入 notes。
- **未收录**：`openai/skills` 虽是 Codex 技能目录且 2.98 万 star，但仓库无 LICENSE、最后提交停在 2026-06-24，且与库内 96 条 Skill 重叠；`clipy-recorder/clipy` fork 数（4,766）高于 star 数，热度异常且本质是录屏工具；`mrnote-ai/MRNote` 是 AI 办公套件，但与现有办公 / 工作台条目边界重叠，先观察；`failsafe-security/artex` 是库内 `BaaRai/ARTEX` 的英文审计分支，重复；`FrigadeHQ/yogurt` 与个人助理 / 会议纪要类条目重叠；`51bodila/all-uncensored-ai`、`PurpleDoubleD/locally-uncensored` 同属本地无审查工作台，延续前一日口径；`qianyiai/KuroCat` 是桌面宠物，选型价值不足；`RitOnchain/awesome-free-ai-apis`、`lobehub/awesome-rsi` 是纯清单；`1276486/ZERO-X-Bypass-Jailbreak` 是越狱 / 提示注入工具，不收录；`xuliang2024/video-watermark-remover`、`juansebsol/re-pixel` 是通用视频 / 图像工具，AI 只是实现手段；`jd-opensource/JoyAI-Video-Edit` 与库内视频生成 / 编辑条目重叠，先观察；`huawei-bayerlab/marigold-v2` 996 star，差 4 星未达门槛；`SteelmanLabs/Dexter-1-0.8B` 353 likes 但下载仅 1,250，VLA 小模型先观察；`thinkingmachines/Inkling-2-Mini-Base` 371 likes 已过线，但官方明确是研究用 base checkpoint、不做助手，暂放观察；`unsloth/Qwen4-35B-A3B-GGUF`、`Comfy-Org/*`、日期快照与量化包按口径不重复收录；`datawhalechina/how-agentic` 是教程类，中文路线已覆盖。
- **数据产物**：`data/meta.json` count 1735 → 1749、generated_at 2026-12-15；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1749，README 场景表更新为 433/186/416/319/119/99/197；构建 `built 1749 entries -> dist/ (1766 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.9、count 1749、generated_at 2026-12-15。

# 2026-12-14 · v0.17.8 · 每日收录（1723 → 1735）

- **新增 12 条**：GitHub 10 条、HF 开放权重 2 条。GitHub：Grok Build（Agent / Agent Harness）、LearnHarness（Agent / Agent Harness）、DSH Desktop（Agent / 垂直与办公 Agent）、ZCode（Agent / ADE / 工作台）、Game-Anything（Agent / 垂直与办公 Agent）、Sculta（生成媒体 / 3D 与数字人）、Luna Translator（生成媒体 / 语音音频）、llmfit（推理与训练 / 端侧推理）、Covex Neuron（推理与训练 / 推理引擎）、mcpfs（工具与协议 / MCP 开发与生态）。HF：Magenta RealTime 3（生成媒体 / 语音音频）、Universal Brain Model Base（模型 / 多模态模型）。
- **分类口径**：Grok Build 是 xAI 的终端编码 Agent 与运行时，落 Agent Harness，不按编码 Agent 计；LearnHarness 是围绕「学习」的单 Agent 运行外壳，落 Agent Harness，场景放学习与教学；DSH Desktop 是 DeepSeek Harness 的桌面办公客户端，落垂直与办公 Agent，不混进 ADE；ZCode 是桌面 / Web / 终端三端的编程工作台，落 ADE / 工作台；Game-Anything 是把知识生成游戏的教育垂直 Agent，落垂直与办公 Agent；Sculta 是给 Agent 用的 3D 建模引擎，落 3D 与数字人；Luna Translator 输出实时译音与字幕，落语音音频；llmfit 只做硬件适配与容量规划、不起服务，落端侧推理；Covex Neuron 是 Trainium 上的 vLLM 推理引擎，落推理引擎；mcpfs 把 MCP server 挂成文件系统，落 MCP 开发与生态；Magenta RealTime 3 是实时伴奏音乐模型，Universal Brain 是跨 EEG/MEG/iEEG/fMRI/fNIRS 的脑电解码基座，落多模态模型。
- **数据口径**：条目 1723 → 1735；类型归属 1776 → 1788，二级 1826 → 1838，场景 1743 → 1755；多归属 115 条（6.6%）不变。类型：Agent 350→355、生成媒体 235→238、推理与训练 207→209、模型 260→261、工具与协议 336→337，检索与知识 150、评测与观测 124、清单 114 不变。重点二级归属：Agent Harness 22→24、垂直与办公 Agent 48→50、ADE / 工作台 28→29、3D 与数字人 32→33、端侧推理 34→35、推理引擎 30→31、MCP 开发与生态 49→50、语音音频 76→78、多模态模型 85→86，记忆 18 不变。场景：编程开发 427→430、研究与分析 414→415、工作与生活 180→182、内容创作 315→317、学习与教学 117→119、模型与部署 192→194，数据与自动化 98 不变。8 类型 / 43 二级 / 7 场景口径不变，未改 `scripts/taxonomy.py`，本轮未改现有条目主分类。
- **许可与门槛提示**：Grok Build、ZCode、Covex Neuron、mcpfs、Luna Translator 为 Apache-2.0；LearnHarness 为 AGPL-3.0；DSH Desktop、llmfit、Game-Anything 为 MIT；Sculta 为 GPL-3.0。Magenta RealTime 3 权重 CC-BY-4.0、代码 Apache-2.0；Universal Brain Model Base 为 CC-BY-NC-4.0，不可商用。12 条均达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录；GitHub 最低为 Covex Neuron 3,471 star、mcpfs 3,906 star；HF 为 Magenta 453 likes / 14,969 下载、Universal Brain 373 likes / 35,262 下载。Grok Build 公开树最后一提交 2026-09-29（monorepo 定期同步）、Covex Neuron 只支持 Trainium2 且当前主打 Amazon Ergo、mcpfs 官方标注 developer demo、Luna 自托管只覆盖四端、Sculta 为 GPL 且不等同完整 DCC、Magenta 只发 TFLite 伴奏模型、Universal Brain 只放 Base encoder 且训练子集有限，以上均写入 notes。
- **未收录**：`twobirdsfly/Hentai-Park` 为成人内容客户端，`antoniaci/blackbird` 为 OSINT 账号搜索，`abhinavxd/libredesk` 为客服工单系统，`Infisical/infisical` 为密钥基础设施，均与 AI 索引无关；`VoltAgent/awesome-design-md` 是纯 DESIGN.md 清单；`tangency-labs/solidcraft` 是通用参数化 CAD，AI 关联只在 MCP 自动化，且与 Sculta 定位重叠；`expo/exact`、`vercel-labs/ui` 是通用应用 / UI 框架，AI 不是主用途；`weightspacelabs/theta-3B` 权重空间研究过窄、社区采用少；`thinkingmachines/Inkling-2-Mini-Base` 295 likes，未达 HF 门槛；`koala73/worldmonitor` 偏通用情报看板，延续前一日口径；`shiyu-coder/Kronos` 是金融 K 线时序基础模型，现有二级没有时序位，暂放观察不硬塞；`PurpleDoubleD/locally-uncensored` 与本地 AI 工作台重叠；`Niko1221/Strata`、`jesdga95/basalt`、`stablyai/orca`、`BaaRai/ARTEX`、`microsoft/FreeHand`、`mdiri-ai/SoduWork`、`xai-org/grok-build` 之外的同周 Trending 项目多数已在库，未重复新增。
- **数据产物**：`data/meta.json` count 1723 → 1735、generated_at 2026-12-14；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1735，README 场景表更新为 430/182/415/317/119/98/194；构建 `built 1735 entries -> dist/`，`entries.json` / `entries-lite.json` 的 version 0.17.8、count 1735、generated_at 2026-12-14。

# 2026-12-13 · v0.17.7 · 每日收录（1714 → 1723）

- **新增 9 条**：GitHub 6 条、HF 开放权重 3 条。GitHub：Harness²（Agent / Agent Harness）、DeepInfer（推理与训练 / 推理服务与部署）、TrueForge（Agent / Agent Harness）、Laya（模型 / 多模态模型）、MemSearch（Agent / 记忆）、Hyper-Extract（检索与知识 / GraphRAG）。HF：ACE Music V1 Flash（生成媒体 / 语音音频）、Cohere Transcribe 2 Nano（模型 / 语音识别）、Vidu S3（生成媒体 / 视频生成）。
- **分类口径**：Harness² 是递归优化 harness 的研究框架，TrueForge 是把模型、MCP、Skill、沙箱与审批串起来的运行时，两者都放 Agent Harness，不混进 ADE 或编排架构；DeepInfer 目前只做 DeepSeek-V4.1-Flash 的离线推理，落推理服务与部署，不按通用推理引擎计；Laya 是非自回归决策模型，按多模态模型收，场景放数据与自动化；MemSearch 只做编码 Agent 的记忆存取与召回，落记忆；Hyper-Extract 的主产物是知识图谱 / 超图，落 GraphRAG；ACE Music 是本地歌曲生成权重，Cohere Nano 是 450M ASR，Vidu S3 是实时数字人与视频编辑权重。
- **数据口径**：条目 1714 → 1723；类型归属 1767 → 1776，二级 1817 → 1826，场景 1734 → 1743；多归属 115 条（6.7%）不变。类型：Agent 347→350、模型 258→260、生成媒体 233→235、推理与训练 206→207、检索与知识 149→150，工具与协议 336、评测与观测 124、清单 114 不变。二级：Agent Harness 20→22、多模态模型 84→85、语音识别 38→39、记忆 17→18、GraphRAG 30→31、推理服务与部署 32→33、语音音频 75→76、视频生成 57→58。场景：编程开发 425→427、工作与生活 179→180、研究与分析 412→414、内容创作 313→315、数据与自动化 97→98、模型与部署 191→192，学习与教学 117 不变。8 类型 / 43 二级 / 7 场景口径不变，未改 `scripts/taxonomy.py`，本轮未改现有条目主分类。
- **许可与门槛提示**：Harness²、DeepInfer、Laya、Hyper-Extract 为 Apache-2.0，TrueForge、MemSearch 为 MIT；Cohere Transcribe 2 Nano 为 Apache-2.0。ACE Music V1 Flash 为 ace-music-v1-flash-community-license，Vidu S3 为 Vidu S3 社区模型协议，均不是 OSI 标准许可，商用与分发前要逐条读。9 条均达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录；GitHub 最低为 MemSearch 3,045 star，HF 最低为 ACE Music 434 likes / 1,251 下载、Cohere Nano 482 likes / 18,006 下载、Vidu S3 605 likes / 0 下载（社区部署案例仍少）。Harness² 依赖 Vertex AI 与部分 Docker / Pandoc / Poppler 任务、DeepInfer 依赖 SM100 或 Ascend 950、TrueForge 本地模式无登录、MemSearch 默认下载约 558MB bge-m3、Hyper-Extract 需另配 LLM 与 embedding、ACE Music 只放权重、Vidu S3 代码与模型分离，以上均写入 notes。
- **未收录**：Trending 与主题搜索里的 `mksglu/context-mode`、`langbot-app/LangBot`、`NousResearch/hermes-agent`、`DietrichGebert/ponytail`、`weave-os/router`、`magnitudedev/magnitude`、`jesdga95/basalt`、`BitterSecurity/Decepticon`、`thesysdev/openui`、`Niko1221/Strata`、`andrewyng/openworker`、`stablyai/orca`、`jundot/omlx`、`cloudflare/security-audit-skill` 已在库；`browser-use/jev-ultrafast` 已并入 Browser Use 的 `mode='ultrafast'`，仓库保留为原始实验，不重复展开；`deepseek-ai/dsh-superagent-prototype` 明确是研究原型；`PurpleDoubleD/locally-uncensored` 与现有本地 AI 工作台重叠；`CopilotKit/OpenBot` 与库内 `nightly-labs/openbot` 重名，先不混入；`omnigent-ai/omnigent` 与现有 OpenHarness / Happy 的 meta-harness 定位重叠，暂不重复收录；`NVIDIA/skills` 是厂商技能目录而非单一工具；`gpt2`、`bert`、经典 Whisper 等基础模型已有代表条目，`*-GGUF`、`*-FP8`、`Comfy-Org/*`、日期快照不重复收录。
- **数据产物**：`data/meta.json` count 1714 → 1723、generated_at 2026-12-13；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1723，README 场景表更新为 427/180/414/315/117/98/192；构建 `built 1723 entries -> dist/`，`entries.json` / `entries-lite.json` 的 version 0.17.7、count 1723、generated_at 2026-12-13。

# 2026-12-12 · v0.17.6 · 每日收录（1702 → 1714）

- **新增 12 条**：GitHub 10 条、HF 开放权重 2 条。GitHub：oh-my-pi（Agent / 编码与开发 Agent）、Planning with Files（工具与协议 / Skill）、Happy（Agent / ADE / 工作台）、DocsGPT（检索与知识 / RAG 框架）、SANA（生成媒体 / 图像生成）、Genkit（Agent / 编排架构）、MLX-Audio（生成媒体 / 语音音频）、HolmesGPT（Agent / 垂直与办公 Agent）、OpenHarness（Agent / Agent Harness）、CC Safety Net（评测与观测 / 安全与红队）。HF：OCRia-nano 1.5（检索与知识 / 文档解析）、Ideogram 4.6 Dev（生成媒体 / 图像生成）。
- **分类口径**：oh-my-pi 是具体编码 Agent，不放进 ADE；Happy 是同时编排 Claude Code / Codex / Grok 的多端工作台，落 ADE / 工作台；OpenHarness 是跨本机与服务器的运行外壳，落 Agent Harness。Planning with Files 只提供文件规划与回灌 hooks，不自己启动 Agent，落 Skill 而不是 Harness。DocsGPT 主 RAG 框架、次垂直与办公 Agent；SANA 主图像生成、次视频生成；Genkit 是应用编排框架，不按 Harness 计；HolmesGPT 主 SRE 垂直 Agent、次可观测与追踪；CC Safety Net 是执行前命令护栏，落安全与红队；OCRia 是文档解析管线，Ideogram 是图像编辑权重。
- **数据口径**：条目 1702 → 1714；类型归属 1753 → 1767，二级 1802 → 1817，场景 1722 → 1734；多归属 112 → 115 条（6.6% → 6.7%）。类型：Agent 341→347、工具与协议 335→336、检索与知识 147→149、评测与观测 122→124、生成媒体 230→233，模型 258、推理与训练 206、清单 114 不变。二级：编码与开发 Agent 73→74、ADE / 工作台 27→28、编排架构 72→73、垂直与办公 Agent 46→48、Agent Harness 19→20、Skill 95→96、RAG 框架 44→45、文档解析 42→43、安全与红队 33→34、可观测与追踪 30→31、图像生成 72→74、视频生成 56→57、语音音频 74→75。场景：编程开发 419→425、研究与分析 410→412、内容创作 310→313、模型与部署 190→191；工作与生活 179、学习与教学 117、数据与自动化 97 不变。8 类型 / 43 二级 / 7 场景口径不变，未改 `scripts/taxonomy.py`；本轮未改现有条目主分类。
- **许可与门槛提示**：oh-my-pi、Planning with Files、Happy、DocsGPT、MLX-Audio、OpenHarness、CC Safety Net 为 MIT；SANA、Genkit、HolmesGPT 为 Apache-2.0；OCRia 为自定义许可，Ideogram 4.6 Dev 为 Ideogram Non-Commercial（非商用免费，年收入低于 100 万美元可商用，托管 API 需另签）。12 条均达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录；最低 star 为 OpenHarness 1,588，HF OCRia 638 likes / 40,063 下载、Ideogram 831 likes / 3,749 下载。SANA 代码与各权重许可分开、OCRia 需经 LiteParse 调用、Ideogram 的 gated 与显存要求均写入 notes。
- **未收录**：`baidu/Unlimited-SVG`、`kyutai-labs/pocket-tts`、`CohereLabs/cohere-transcribe-2.0` 已在库，未重复新增；`sf-skills` 是 Salesforce 专用技能集，覆盖过窄；`worldmonitor` 偏通用情报看板；`fframes` 偏程序化渲染，AI 关联弱；`Infisical/infisical`、`bitcoin/bitcoin`、`zed-industries/gpui`、`xtool` 属于通用基础设施或非 AI 项目；`XiaomingX/ai-money-maker-handbook`、`figma/mcp-server-guide`、`VoltAgent/awesome-design-md` 是清单 / 指南；`PathOfBuilding`、`wacrm` 与 AI 索引无关；`unsloth/*-GGUF`、`*-FP8`、`Comfy-Org/*`、日期快照与量化包不重复收录。
- **数据产物**：`data/meta.json` count 1702 → 1714、generated_at 2026-12-12；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1714，README 场景表更新为 425/179/412/313/117/97/191；构建 `built 1714 entries -> dist/ (1731 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.6、count 1714、generated_at 2026-12-12。

# 2026-12-11 · v0.17.5 · 每日收录（1691 → 1702）

- **新增 11 条**：GitHub 10 条、HF 开放权重 1 条。GitHub：Elephant-Goldfish Model（工具与协议 / Skill）、TokenEconomizer（工具与协议 / Skill）、Lemo-Opuscar（生成媒体 / 代码生成视频）、FreeVideo（生成媒体 / 视频生成）、llm.asm（推理与训练 / 推理引擎）、EvoOntology（检索与知识 / GraphRAG）、Tracekit（评测与观测 / 可观测与追踪）、sand3d（生成媒体 / 3D 与数字人）、ESP32 iPhone Agent（Agent / 移动端 Agent）、Dossier（Agent / 垂直与办公 Agent）。HF：Nanbeige4.3-3B（模型 / LLM）。
- **数据口径**：条目 1691 → 1702；类型归属 1742 → 1753，二级 1791 → 1802，场景 1711 → 1722；多归属 112 条（6.6%）不变。类型：模型 257→258、Agent 339→341、工具与协议 333→335、检索与知识 146→147、推理与训练 205→206、评测与观测 121→122、生成媒体 227→230，清单 114 不变。
- **分类口径**：EGM 是给编码助手用的设计 / 评审插件，落 Skill，不另立 Agent；TokenEconomizer 是编码 Agent 的成本控制插件，落 Skill；Lemo-Opuscar 用代码生成成片，落「代码生成视频」而非视频模型；FreeVideo 是本地视频生成工作台，落「视频生成」；llm.asm 是运行层不是模型，落「推理引擎」；EvoOntology 为数据 Agent 维护可按需查询的本体，落 GraphRAG；Tracekit 做 Agent 工具调用的策略门禁与防篡改日志，落「可观测与追踪」；sand3d 输出 3D 几何，落「3D 与数字人」；ESP32 iPhone Agent 是手机操作 Agent，落「移动端 Agent」；Dossier 是求职垂直工作台，落「垂直与办公 Agent」；Nanbeige4.3-3B 是 3B 中英 Agent 基座，落 LLM。
- **补薄弱二级（归属口径）**：Skill 93 → 95、代码生成视频 8 → 9、视频生成 55 → 56、推理引擎 29 → 30、GraphRAG 29 → 30、可观测与追踪 29 → 30、3D 与数字人 31 → 32、移动端 Agent 19 → 20、垂直与办公 Agent 45 → 46、LLM 98 → 99。场景归属：编程开发 416 → 419、工作与生活 178 → 179、研究与分析 409 → 410、内容创作 307 → 310、数据与自动化 95 → 97、模型与部署 189 → 190，学习与教学 117 不变。8 类型 / 43 二级 / 7 场景口径不变，未改 `scripts/taxonomy.py`。
- **许可与门槛提示**：Elephant-Goldfish Apache-2.0、TokenEconomizer MIT、FreeVideo Apache-2.0、llm.asm MIT、EvoOntology MIT、Tracekit MIT、sand3d Apache-2.0、ESP32 iPhone Agent MIT、Dossier AGPL-3.0、Nanbeige4.3-3B Apache-2.0。Lemo-Opuscar 是混合许可：代码 MIT，风格文档 CC BY-NC 4.0，商业复用风格库需单独授权；上述许可与硬件 / 宿主限制均写入 notes。11 条均达到 1000 star 或 HF likes 300 / 下载 30 万门槛，无例外收录。
- **未收录**：`Ebony-Vinyl/dsh-our-free-model` 是免费额度插件模式，与收录口径不符；`zed-industries/gpui`、`bitcoin/bitcoin`、`Infisical/infisical`、`laravel/rust`、`ArnasDon/wacrm` 与 AI 索引无关或偏通用基础设施；`XiaomingX/ai-money-maker-handbook`、`youngyangyang04/llm-master`、`punkpeye/awesome-remote-mcp-servers` 是纯清单 / 教程；`figma/mcp-server-guide` 是使用指南不是服务实现；`google/medgemma-2-*` 仍为 gated 医疗模型，许可与用途需单独评估；`unsloth/*-GGUF`、`*-FP8`、`Comfy-Org/*`、日期快照与量化包不重复收录；`ARTEX`、`Magpie`、`dsh-Go`、`SoduWork`、`FreeHand`、`Mika`、`n8n/nod`、`agent-memory`、`mobile-agent-testers` 等已在库，未重复新增。
- **数据产物**：`data/meta.json` count 1691 → 1702、generated_at 2026-12-11；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1702；顺带把 README 的场景计数从历史旧值校正为当前值，并把「1 万星」文案改为与收录门槛一致的「1000 星」。构建 `built 1702 entries -> dist/ (1719 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.5、count 1702、generated_at 2026-12-11。

# 2026-12-10 · v0.17.4 · 每日收录（1682 → 1691）

- **新增 9 条**：GitHub 6 条、HF 开放权重 3 条。GitHub：Hindsight（Agent / 记忆）、OpenHuman（Agent / Agent Harness）、CC Switch（推理与训练 / API 网关与路由）、Google Agents CLI（工具与协议 / Skill）、Sellbird（Agent / 垂直与办公 Agent）、OpenEvolve（Agent / 编码与开发 Agent）。HF：Mirage（模型 / 多模态模型）、Gemma 4 31B Instruct（模型 / 多模态模型）、Chatterbox（生成媒体 / 语音音频）。
- **仓库迁移 3 条（不新增重复条目）**：`block/goose` → `aaif-goose/goose`；`lobehub/lobe-chat` → `lobehub/lobehub`；`QuivrHQ/quivr` → `The-Vibe-Company/quivr`。旧地址均 301，`data/meta.json` 的键同步迁移；同时更新摘要：Goose 改为开放 Agent 工具包，LobeHub 改为团队 AI 工作台，Quivr 改为文档 / 图像搜索与告警引擎。
- **分类口径**：Hindsight 只做记忆存取，落「记忆」；OpenHuman 是单 Agent 运行外壳，落「Agent Harness」；CC Switch 是本地 provider / 路由管理器，落「API 网关与路由」；Google Agents CLI 是编码助手技能包，落「Skill」；Sellbird 是销售垂直 Agent；OpenEvolve 是面向算法搜索的编码 Agent，场景为研究与分析；Mirage 是结构化视觉抽取模型，场景为数据与自动化；Gemma 4 31B 与 Chatterbox 分别落「多模态模型」「语音音频」。
- **数据口径**：1682 → 1691；类型归属 1733 → 1742，二级 1782 → 1791，场景 1702 → 1711，多归属 112（6.6%）。类型：Agent 335→339、工具与协议 332→333、模型 255→257、推理与训练 204→205、生成媒体 226→227，其余不变。二级：记忆 16→17、Agent Harness 18→19、API 网关与路由 33→34、Skill 92→93、垂直与办公 Agent 44→45、编码与开发 Agent 72→73、多模态模型 82→84、语音音频 73→74。场景：编程开发 413→416、工作与生活 177→178、研究与分析 408→409、内容创作 305→307、数据与自动化 94→95、模型与部署 188→189，学习与教学 117 不变。
- **许可与门槛提示**：Hindsight MIT、OpenHuman GPL-3.0、CC Switch MIT、Google Agents CLI Apache-2.0、Sellbird AGPL-3.0、OpenEvolve Apache-2.0；Mirage Apache-2.0、Gemma 4 Apache-2.0、Chatterbox MIT。全部达到 1000 star 或 HF likes 300 / 下载 30 万门槛；Sellbird 的自动外呼默认需人工审批，OpenHuman 仍是 early beta，Hindsight 的记忆抽取依赖额外模型，以上均写入 notes。
- **未收录**：`esengine/DeepSeek-Reasonix` 已宣布 2026-11-12 停止维护；`anthropics/formal-math` 是形式化证明集合而非工具 / 模型；`SulphurAI/Sulphur-3` 是 MiniMax-H3 的社区 finetune，许可与用途需单独评估；`PurpleDoubleD/locally-uncensored`、`Pinvou/pinvou-agent`、`happier-dev/happier`、`BytePioneer-AI/codex-host` 与现有 ADE / Harness 条目重叠，暂不重复展开；`unsloth/*-GGUF`、`*-FP8`、`Comfy-Org/*`、日期快照与量化包不重复收录。
- **数据产物**：`data/meta.json` count 1682 → 1691、generated_at 2026-12-10；`README.md` 与 `site/templates/about.html` 项目数口径同步为 1691；构建 `built 1691 entries -> dist/`，`entries.json` / `entries-lite.json` version 0.17.4、count 1691、generated_at 2026-12-10。main push 将触发 Pages 部署。

# 2026-12-09 · v0.17.3 · 采纳 Issue #1（Orkas 归类修正）

- **采纳提名**：Issue #1 提名 `Orkas-AI/Orkas`。条目已存在，本次不新增重复记录；主分类由 `Agent / 编码与开发 Agent` 改为 `Agent / ADE / 工作台`，主场景由 `编程开发` 改为 `工作与生活`。理由：Orkas 是桌面 Agent 团队工作台，覆盖研究简报、PPT、文档、图像与电商分析，不只做编码。
- **同类归并**：把同一形态的 `eigent-ai/eigent` 从 `编码与开发 Agent` 调到 `ADE / 工作台`，主场景改为 `工作与生活`；`iOfficeAI/AionUi` 保持 `ADE / 工作台`，主场景改为 `工作与生活`。`different-ai/openwork`、`NanmiCoder/cc-haha`、`zeronsh/zeron` 等仍按编码工作台保留，避免把纯编码外壳混进办公场景。
- **数据口径**：Orkas stars 7701 → 7712、updated 2026-12-06 → 2026-12-09；总数保持 1682。类型 / 二级 / 场景归属总数不变；二级口径 `编码与开发 Agent` 74 → 72、`ADE / 工作台` 22 → 24；场景口径 `编程开发` 416 → 413、`工作与生活` 173 → 176。
- **Issue 范围**：仓库当前只有 #1 这一条提名 issue，未发现其他同类提名 issue；本次按该 issue 的归类建议完成修正，并在条目 notes 中补上安装包 / 源码版与审批边界。

# 2026-12-09 · v0.17.2 · 每日收录（1670 → 1682）

- **新增 12 条**：GitHub 8 条、HF 开放权重 4 条。GitHub：Magpie（推理与训练 / API 网关与路由）、FreeHand（Agent / Agent Harness）、PixelRAG（检索与知识 / RAG 框架）、LongMemory（Agent / 记忆）、ReMe（Agent / 记忆）、Snyk Agent Scan（评测与观测 / 安全与红队）、OpenWork（Agent / ADE / 工作台）、VoiceStudio（生成媒体 / 语音音频）。HF：GLM-5.3-Flash（模型 / 多模态模型）、Cohere Transcribe 2（模型 / 语音识别）、Ming-Image-0.2-Design（生成媒体 / 图像生成）、Libra-TTS（生成媒体 / 语音音频）。
- **仓库迁移 4 条（不新增重复条目）**：`All-Hands-AI/OpenHands` → `OpenHands/OpenHands`；`jlowin/fastmcp` → `PrefectHQ/fastmcp`；`google/a2ui` → `a2ui-project/a2ui`；`OpenInterpreter/open-interpreter` → `openinterpreter/openinterpreter`。四条旧地址均 301，`data/meta.json` 的键同步迁移。
- **纠正 1 条明显错分**：Open Interpreter 已从「自然语言操作电脑」转为面向低成本开源模型的终端编码 Agent，主分类由 工具与协议 / 电脑操作 改为 Agent / 编码与开发 Agent，场景改为编程开发；不新增条目。
- **补薄弱二级（归属口径）**：API 网关与路由 32 → 33、Agent Harness 17 → 18、记忆 14 → 16、ADE / 工作台 24 → 25、RAG 框架 43 → 44、安全与红队 32 → 33、多模态模型 81 → 82、语音识别 37 → 38、图像生成 71 → 72、语音音频 71 → 73、编码与开发 Agent 73 → 74；电脑操作 37 → 36（Open Interpreter 迁出）。类型 330 → 335（Agent）、333 → 332（工具与协议）、120 → 121（评测与观测）、145 → 146（检索与知识）、253 → 255（模型）、203 → 204（推理与训练）、223 → 226（生成媒体）。8 类型 / 43 二级 / 7 场景口径不变，未改 `scripts/taxonomy.py`。
- **分类口径**：Magpie 是本地模型网关，落「API 网关与路由」；FreeHand 是单 Agent 运行外壳，落「Agent Harness」；PixelRAG 用截图做检索，落「RAG 框架」；LongMemory、ReMe 都只做记忆存储与召回，落「记忆」；Snyk Agent Scan 做 Agent/MCP/Skill 风险扫描，落「安全与红队」；OpenWork 是桌面 Agent 工作台，落「ADE / 工作台」；VoiceStudio 输出语音，落「语音音频」；GLM-5.3-Flash 是原生多模态基座，落「多模态模型」；Cohere Transcribe 2 落「语音识别」；Ming-Image 落「图像生成」；Libra-TTS 落「语音音频」。
- **许可与门槛提示**：OpenWork 仓库为 MIT + `/ee` Enterprise Edition 的混合许可，GitHub 识别为 NOASSERTION；VoiceStudio 为 AGPL-3.0，Pro/Cloud 是商业服务；GLM-5.3-Flash、Cohere Transcribe 2、Ming-Image、Libra-TTS 分别为 MIT / Apache-2.0 / MIT / Apache-2.0。Cohere Transcribe 2 在 12-07 仅 207 likes、10 次下载，未达门槛，今日升至 474 likes、3,334 次下载，按规则收录；VoiceStudio 此前 404 删除，今日恢复 200 且仍在更新，重新收录。以上均写进 notes。
- **数据产物**：`data/meta.json` count 1670 → 1682、generated_at 2026-12-09；`README.md` 与 `site/templates/about.html` 的项目数口径同步为 1682；构建 `built 1682 entries -> dist/`，`entries.json` / `entries-lite.json` 的 version 0.17.2、count 1682、generated_at 2026-12-09；12 个新增/恢复详情页均生成。归属总数：类型 1733、二级 1782、场景 1702，多归属 112（6.7%）。
- **未收录**：`browser-use/browser-harness` 已并入 Browser Use 生态，暂不重复展开；`google/agents-cli` 的 Skill 覆盖已较足；`google/medgemma-2-*` 为 gated 医疗模型，许可与用途需单独评估；`Infisical/infisical`、`netdata/netdata`、`tidb` 等偏通用基础设施；`Qwen4`、`DeepSeek-V4.1-Flash` 的日期快照/量化包不重复收录。
# 2026-12-08 · v0.17.1 · 每日收录（1661 → 1670）

- **新增 10 条**：GitHub 7 条、HF 开放权重 3 条。GitHub：Magnitude（推理与训练 / 推理引擎）、Paradev（Agent / ADE / 工作台）、DSH Go（Agent / 移动端 Agent）、MemMachine（Agent / 记忆）、Treg（工具与协议 / 交互协议）、NVIDIA NemoClaw（Agent / Agent Harness）、Lumine 2（Agent / 垂直与办公 Agent）。HF：PaddleOCR-VL-1.8（模型 / 多模态模型）、Kandinsky ImageSR 2.0（生成媒体 / 图像生成）、FLUNG 8B（模型 / LLM）。
- **移除 1 条**：`debpalash/VoiceStudio` 已 404，原条目为幽灵记录，连同 meta 中的仓库键一起删除；同名镜像 `VoiceStudio-Labs/VoiceStudio` 仅 258 star，未达收录门槛，未替换。
- **补薄弱二级（归属口径）**：LLM 97 → 98、多模态模型 79 → 81、图像生成 70 → 71、推理引擎 28 → 29、ADE / 工作台 23 → 24、移动端 Agent 18 → 19、记忆 13 → 14、交互协议 11 → 12、Agent Harness 15 → 17、垂直与办公 Agent 43 → 44；另文档解析 41 → 42、端侧推理 33 → 34、编排架构 71 → 72、MCP 开发与生态 48 → 49。8 类型 / 43 二级 / 7 场景口径不变。
- **分类口径**：Magnitude 是本地运行层，落「推理引擎」并双计「端侧推理」；Paradev 是创建 / 并行运行 / 检查编码 Agent 的工作台，主归「ADE / 工作台」、次归「编排架构」；DSH Go 是手机端 Harness 客户端，主归「移动端 Agent」、次归「Agent Harness」；MemMachine 只做记忆存储与召回，落「记忆」；Treg 是 Agent 工具路由，主归「交互协议」、次归「MCP 开发与生态」；NemoClaw 是沙箱运行外壳，落「Agent Harness」；Lumine 2 是游戏垂直 Agent，主归「垂直与办公 Agent」、次归「多模态模型」；PaddleOCR-VL-1.8 是文档解析 VLM，主归「多模态模型」、次归「文档解析」；Kandinsky ImageSR 2.0 输出增强图像，落「图像生成」；FLUNG 8B 是语言流基座，落「LLM」。
- **许可与门槛提示**：Treg 是 Apache-2.0 加「不得转售托管服务」附加条款，GitHub 识别为 NOASSERTION；FLUNG 8B 是 CC BY-NC 4.0，只允许非商业研究；NemoClaw 的 main 分支是 v0 legacy 安装器，v1 Agent Configs 在 v1 分支；Lumine 2 只在 RTX 5090 / H100 上测过；以上均写进 notes，商用或生产部署前需重新核对。
- **数据产物**：`data/meta.json` count 1661 → 1670、generated_at 2026-12-08；`README.md` 与 `site/templates/about.html` 的项目数口径同步为 1670；构建 `built 1670 entries -> dist/`，`entries.json` / `entries-lite.json` 的 version 0.17.1、count 1670、generated_at 2026-12-08。
- **未收录**：`Infisical/infisical`、`superplanehq/superplane` 等偏通用基础设施 / 工作流，不作为 AI 索引主条目；`CohereLabs/cohere-transcribe-2.0` 仅 207 likes、10 次下载，未达门槛；`argmaxinc/whisperkit-coreml`、`unsloth/Qwen4-35B-A3B-GGUF`、`Comfy-Org/*` 等是已有模型的转换 / 打包页，不重复收录；`a2ui-project/a2ui`、`OpenHands/OpenHands` 等是现有条目的仓库迁移，本轮不新增重复条目。
# 2026-12-07 · v0.17.0 · 每日收录（1651 → 1661）

- **新增 10 条**：GitHub 5 条、HF 开放权重 5 条。GitHub：Basalt（推理与训练 / 推理引擎）、ICM Architect（工具与协议 / Skill）、agent-memory（Agent / 记忆）、Reef（Agent / Agent Harness）、Qwen Audio Agent（生成媒体 / 语音音频）。HF：Qwen3.5-9B、Kimi K3.1 Pro（模型 / 多模态模型）、pyannote Speaker Diarization Community-1（模型 / 语音识别）、SAM 3D Body（生成媒体 / 3D 与数字人）、Unlimited-SVG（生成媒体 / 图像生成）。
- **补薄弱二级（归属口径）**：多模态模型 77 → 79、语音识别 36 → 37、3D 与数字人 30 → 31、图像生成 69 → 70、语音音频 71 → 72、推理引擎 27 → 28、Skill 91 → 92、记忆 12 → 13、Agent Harness 14 → 15。8 类型 / 43 二级 / 7 场景口径不变，没有新增、改名或迁移二级。
- **分类口径**：Qwen3.5-9B 与 Kimi K3.1 Pro 都是开放权重多模态基座，落「多模态模型」；pyannote 是说话人分离管线不是通用 ASR，落「语音识别」；SAM 3D Body 输出人体网格，落「3D 与数字人」；Unlimited-SVG 输出可编辑 SVG，落「图像生成」；Basalt 是运行层不是模型，落「推理引擎」；ICM Architect 是 SKILL.md 方法包，落「Skill」；agent-memory 只做记忆存储与检索，落「记忆」；Reef 是单 Agent 的自改进运行外壳，落「Agent Harness」；Qwen Audio Agent 是语音交互运行时，落「语音音频」。
- **许可与门槛提示**：Kimi K3.1 Pro 是自定义许可，pyannote Community-1 与 SAM 3D Body 是 gated（分别 CC-BY-4.0 / SAM License），Qwen3.5-9B 是 Apache-2.0，Unlimited-SVG 是 MIT；以上均写进 notes，商用或离线部署前需重新核对。
- **数据产物**：`data/meta.json` count 1651 → 1661、generated_at 2026-12-07；`README.md` 与 `site/templates/about.html` 的项目数口径同步为 1661；构建 `built 1661 entries -> dist/ (1678 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.0、count 1661、generated_at 2026-12-07；10 个新增详情页均生成。
- **未收录**：`Ebony-Vinyl/dsh-our-free-model` 是免费额度插件模式，与收录口径不符；`asgeirtj/system_prompts_leaks`、`f/prompts.chat` 是提示词/资源合集，不是代码或模型；`the-daviddias/Front-End-Checklist`、`kunkundi/crossdesk` 与 AI 索引无关；`VoltAgent/awesome-design-md` 是纯清单；`anthropics/formal-math` 是 Lean 形式化研究工件，现有分类没有合适落点；`p-e-w/heretic` 已归档。
- **未恢复项**：增速榜与站内出站点击埋点仍为下线状态；`growth/submissions/` 原样保留。

# 2026-12-06 · v0.17.0 · 每日收录（1642 → 1651）

- **新增 9 条**：GitHub 2 条、HF 开放权重 7 条。GitHub：Strata（推理与训练 / 推理服务与部署）、OpenMontage（生成媒体 / 视频生成）。HF：MiniMax H3（生成媒体 / 视频生成）、Nemotron-Labs-Image-30B-A3B（生成媒体 / 图像生成）、Qwen3.8-Flash-Next、Unlimited-OCR（模型 / 多模态模型）、EmbeddingGemma 2（模型 / 嵌入与重排）、CellGemma（模型 / LLM）、Spark-X2.6-4B（模型 / 端侧小模型）。
- **补薄弱二级（归属口径）**：多模态模型 75 → 77、LLM 96 → 97、嵌入与重排 21 → 22、端侧小模型 14 → 15、视频生成 53 → 55、图像生成 68 → 69、推理服务与部署 31 → 32。8 类型 / 43 二级 / 7 场景口径不变，没有新增、改名或迁移二级。
- **分类口径**：Strata 是本地运行层不是模型，落「推理服务与部署」；OpenMontage 输出成片，落「生成媒体 / 视频生成」而不是 Agent；MiniMax H3 是原生音视频生成系统，落「视频生成」；Nemotron 的 30B-A3B 是图像生成组件，落「图像生成」；Unlimited-OCR 是 OCR 权重，落「多模态模型」；CellGemma 是非对话生物模型，仍按基座架构落「LLM」，并在 notes 标明不能当聊天模型用。
- **许可提示**：MiniMax H3 是社区许可，Nemotron-Labs-Image-30B-A3B 是 NVIDIA OneWay 非商用许可，OpenMontage 是 AGPL-3.0；三者都写进 notes，商用前需单独核对。
- **数据产物**：`data/meta.json` count 1642 → 1651、generated_at 2026-12-06；`README.md` 与 `site/templates/about.html` 的项目数口径同步为 1651；构建 `built 1651 entries -> dist/ (1668 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.0、count 1651、generated_at 2026-12-06；12 个页面本地双端验收（1440 / 390）console error 0、横向溢出 0、外部请求 0。
- **未收录**：`infisical/infisical`、`bitcoin/bitcoin` 与 AI 索引相关性不足；`figma/mcp-server-guide` 是使用指南不是服务实现；`Alishahryar1/free-claude-code` 的免费额度模式与收录口径不符；`p-e-w/heretic` 已归档；`anthropics/formal-math` 是形式化研究工件，现有分类没有合适落点；`supertone-oss-archive/supertonic` 已归档；`volcengine/MineContext` 与 `GeeeekExplorer/nano-vllm` 近半年无提交，暂缓。
- **未恢复项**：增速榜与站内出站点击埋点仍为下线状态；`growth/submissions/` 原样保留。


# 2026-12-05 · v0.17.0 · 每日收录（1627 → 1642）

- **新增 15 条**：GitHub 8 条、HF 开放权重 7 条。GitHub：OpenUI（工具与协议 / 交互协议）、QM（Agent / Agent Harness）、OpenWorker（Agent / Agent Harness）、Honcho（Agent / 记忆）、Decepticon（评测与观测 / 安全与红队）、LocalAI（推理与训练 / 推理服务与部署）、FreeToken（推理与训练 / 端侧推理）、Agent Reach（工具与协议 / 爬虫与采集）。HF：Qwen4-35B-A3B、Inkling 2 Mini、SAM 3（模型 / 多模态模型）、Amazon Ergo（模型 / LLM）、Ternary Bonsai 2.5 27B（模型 / 端侧小模型）、Haru-4B（生成媒体 / 语音音频）、FLUX.3 Image Klein（生成媒体 / 图像生成）。
- **补薄弱二级（归属口径）**：Agent Harness 12 → 14、Agent 记忆 11 → 12、交互协议 10 → 11、端侧小模型 13 → 14、端侧推理 32 → 33、推理服务与部署 30 → 31、安全与红队 31 → 32、爬虫与采集 26 → 27、多模态模型 72 → 75、LLM 95 → 96、语音音频 70 → 71、图像生成 67 → 68。8 类型 / 43 二级 / 7 场景口径不变，没有新增、改名或迁移二级。
- **分类口径**：OpenUI 是模型生成 UI 的协议/运行时，落「交互协议」而不是 Agent 框架；QM、OpenWorker 都是单 Agent 运行外壳，落「Agent Harness」，不重复计编排；Honcho 只做记忆存储与检索，落「记忆」；Decepticon 与已有 Strix、Shannon 同为授权红队工具，落「安全与红队」；FreeToken 是边缘 MoE 运行层，落「端侧推理」；Agent Reach 是 Agent 的网页接入技能，落「爬虫与采集」。
- **门槛与例外**：`MiniCPM5-15B-A2.5B` 的 HF likes 已从 297 升至 665（下载 3,773），超过 300 条门槛，**撤销例外标记**，条目 notes 改为正常描述，`docs/known-issues.md` 保留历史并记录状态更新。
- **数据产物**：`data/meta.json` count 1627 → 1642、generated_at 2026-12-05；`README.md` 与 `site/templates/about.html` 的项目数口径同步为 1642；构建 `built 1642 entries -> dist/ (1659 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.0、count 1642。
- **未收录**：`memodb-io/Acontext` 官方标注不再维护；`ContextualAI/gritlm` 2025-06 后停更；`ComposioHQ/awesome-claude-skills` 是纯资源清单；`AIDC-AI/Pixelle-Video` 最后提交停在 2026-06，暂缓；`DeepSeek-V4.1-Flash-1017` 是库内 V4.1-Flash 的日期快照，不重复收录；`anthropics/formal-math` 是 Lean 形式化研究工件，现有分类里没有合适落点，暂不硬塞。
- **未恢复项**：增速榜与站内出站点击埋点仍为下线状态；`growth/submissions/` 原样保留。

# 2026-12-04 · v0.17.0 · 每日收录（1618 → 1627）

- **新增 9 条**（6 个 GitHub 仓库 + 3 个 HF 开放权重），全部先核 star/♥、最后提交与许可再落库，未收录的都记在评估笔记里：Agent / 记忆 +2（supermemory、memU）、Agent / Agent Harness +1（ruflo）、Agent / 多智能体 +1（MiroFish）、推理与训练 / 端侧推理 +1（LiteRT-LM）、工具与协议 / Skill +1（Claude-BugHunter）、模型 / 嵌入与重排 +1（Mistral-Multimodal-Embed-1B）、模型 / 多模态模型 +1（Granite-Docling v2 2B）、模型 / 端侧小模型 +1（MiniCPM5-15B-A2.5B）。
- **补齐薄弱二级**：记忆 9 → 11、Agent Harness 10 → 12、端侧推理 31 → 32、嵌入与重排 20 → 21、端侧小模型 12 → 13；8 类型 / 43 二级 / 7 场景口径不变，没有新增或改名分类。
- **分类口径**：Claude-BugHunter 是 skill 包本体，落「工具与协议 / Skill」并标红队用途，不重复计「安全与红队」；LiteRT-LM 是运行层不是模型，落「推理与训练 / 端侧推理」；MiroFish 输出推演叙事，落「多智能体」不出现在评测。
- **数据产物**：`data/meta.json` 补 9 条元数据，count 1618 → 1627，与 entries 覆盖率一致；`README.md` 与 `site/templates/about.html` 的项目数口径同步 1627。
- **未恢复项**：增速榜、站内出站点击埋点仍为下线状态；`growth/submissions/` 原样保留。

# 2026-12-03 · v0.17.0 · 版本号统一 + 部署收尾

- **版本号统一**：`scripts/build.py` 的 `APP_VERSION` 从 `16` 改为 `"0.17.0"`，`data/entries.json`、`data/entries-lite.json` 的 `version` 字段与页面版本标识统一为 `0.17.0`；页脚右下角常显 `v0.17.0`（弱化色、像素字，不做中英翻译）。
- **部署收尾**：移除 `deploy.yml` 里已失效的一次性内容包步骤，发布改为构建后从 `dist/` 直接覆盖 `gh-pages`，Publish 使用 `always()`，且不用 force push（`gh-pages` 会拦非快进，改为拉历史换内容后普通 push）；页头 `STAR` 改为构建期抓取本仓库 star，取到数字才内联，star=0 时保持「STAR」文案，同时不再让访客侧请求 GitHub API（此前每页一条 403 console error）。

# 2026-12-03 · v17 · 前端瘦身 + 搜索增强 + 数据口径修复

- **OG/Twitter 卡片**：base/entry 输出 `og:image`（assets/og.png，1200×630）、`og:image:width/height`、`twitter:image`、`twitter:card=summary_large_image`、`og:site_name`、`og:locale`、`og:url`；条目页 `og:type=article`。此前全站 og:image 为 0，分享只有纯文字卡片。
- **首页瘦身**：首屏 SSR 从 1618 张卡降到 100 张，其余由客户端 fetch `data/entries-lite.json` 渐进追加（「加载更多」），筛选/排序/计数/空态一律基于全量索引。首屏 HTML 3,210,897 B（gzip 472,935 B）→ 269,617 B（gzip 38,013 B），降幅 91.6% / 92.0%。
- **搜索增强**：同义词/别名词典（工作流↔workflow、聊天机器人↔chatbot、视频生成↔生成视频↔text-to-video、RAG↔检索增强、TTS、coding agent、multi-agent、记忆↔memory 等）、多词空格 OR 且命中越多越靠前、词序无关、命中 `<mark>` 高亮（TreeWalker 包文本节点，无 innerHTML 注入）、空态给「清除全部筛选」+ 5 个热门词。实测：生成视频 124 条、聊天机器人 196 条、RAG 299 条。
- **详情页保留来源**：卡片链接带 `?from=<当前筛选串>`，条目页「目录」回拼 q/type/sub/scene/quality/sort/lang/theme；手工构造 `?from=` 同样可用；无来源串退回裸首页。
- **可访问性**：内页 `div onclick` 改 `<a href>`（含 about 侧栏、stats/404 内联跳转）、`--dim` 两套主题提到 ≥4.5:1、全局 `:focus-visible`、skip link、导航 landmark、筛选 `aria-pressed`、计数 `aria-live=polite`。
- **历史参考标记**：构建期产出 `hist_ref`（>365 天未提交或归档，共 275 条），卡片徽标 + 条目页徽章 + 筛选栏「排除历史参考」开关（默认不排除）。
- **许可与指标**：SPDX 归一到 `lic_norm`（许可桶 28 → 18，Apache-2.0 663、MIT 562、未标注 251），统计页按归一口径合并；GitHub ★ 与 HF ♥ 分槽标注，日期补年份。
- **新增「记忆」二级**：Agent 下加 `记忆`（EN: Memory），mem0、cognee、MemOS、TencentDB-Agent-Memory、MemPalace、everos、obsidian-wiki、Memori、memvid 共 9 条从「编排架构」迁入；二级 42 → 43，归属总数口径不变。
- **HF 数据集链接修复**：`cais/mmlu`、`MMMU/MMMU`、`gaia-benchmark/GAIA` 三条按 `/datasets/` 生成（此前按模型路径 401）；`fetch_hf.py` 加模型/数据集命名空间探测；全量 138 条 HF 链接实测 200/0 个 4xx。
- **HF 数据进 CI**：`deploy.yml` 在抓仓库元数据之后插入 Fetch HF metadata（continue-on-error，失败条数写 step summary）。
- **RSS**：构建产出 `dist/feed.xml`（最近 30 条，pubDate 只用真实 updated），head 加 `rel=alternate`，页脚加入口，sitemap 收录。
- **数据产物**：`entries.json` 去 indent 改紧凑（2,556,938 → 2,090,704 B）；新增 `data/entries-lite.json`（1,178,813 B）供前端渐进加载；`validate_data.py` 增加 id 唯一、repo 唯一、分类取值、meta.count 一致、meta 覆盖五项断言。
- **对比视图**：首页可勾选 2–3 条并排对比类型/二级、热度、许可、部署形态、文档语言、已知的坑、仓库链接（localStorage 记忆，缺字段显示「—」，不编造）。
- **增速榜与埋点下线（同日决定）**：日/周/月增速榜整块移除（统计页榜单与「积累中」空态、SORT 的「7 日增速」、卡片与详情页 7d/30d 增量、硬指标「上过榜 TOP30」），只保留星数 / 最后提交 / 名称三种排序与两个硬指标；出站点击埋点整套移除（`meta[name=analytics-endpoint]`、`sendBeacon`、`data-entry-id/data-target` 上报、文档接入说明），不留「默认关闭」的半套代码。`data/history.json` 快照仍每日写入，仅作数据留档，不再驱动任何榜单 UI。
- **工程清理**：删除根目录 `tun.log`；`migrate_v*.py` 移入 `scripts/legacy/` 并标注只作历史参考。

# 2026-12-03 · v17 · 文档口径统一 + 社区流程 + 场景选型与提交材料

- **README 口径对齐**：条目数对齐为 1618，写清「项目数 / 归属数」统计口径；分类口径改为 8 类型 / 43 二级 / 7 场景；补「记忆」二级边界（记忆基础设施不算编排框架）；写明多归属上限（类型 ≤3、二级 ≤3、场景 ≤2，主分类置首）、历史参考标记规则（>365 天未提交或已归档）、增速榜「积累中」与周榜满 7 天快照才出的说明；补 `/feed.xml`、`/stats/`、`/about/` 链接与首屏定位说明。
- **CONTRIBUTING 重写**：删除已废弃的 Tier S/A/W/Z 体系与「十类之一 / 六场景之一」表述，改为现行 8/43/7 + 多归属规则；补充收录门槛、摘要与「已知的坑」写法（具体、可核验、不写空话）、提名流程（Issue 模板 → 维护者核对 → 合入 `data/*.json`），并明确不做付费收录、不堆条目。
- **Issue 模板与社区流程**：`.github/ISSUE_TEMPLATE/` 新增 `nominate.yml`（提名）、`bug.yml`（错误 / 死链）、`taxonomy.yml`（分类调整），字段映射到 `id/name/zh/repo/type/sub/summary/notes/tags/host/doclang/scene/alt`；`config.yml` 关闭空白 Issue。新增 `docs/community.md`：提名 → 核对（star / 许可 / 活跃度 / 是否重复）→ 落库 → 署名规则 → 月度新收录 digest 做法。
- **About 页口径对齐**：`site/templates/about.html` 与 README 对齐（1618、8/43/7、多归属、历史参考、增速说明、CC0 数据、不做付费收录），新增「数据口径与已知局限」一节（star 快照、HF likes 抓取时点、计数口径、历史参考含义、开放数据提醒），中英两版文案按现有 `zh-only` / `en-only` 机制补齐。
- **文档补遗**：新增 `docs/known-issues.md`（HF likes 与 API 差异定论、artex 三仓库不重复、移动端首屏体积待复核）；新增 `docs/data-license.md`（CC0 数据字段含义、版本与更新频率、引用模板、非实时数据源提醒）。
- **内容与材料**：`growth/scenes/` 补 7 篇场景选型短文；`growth/submissions/` 补 ecosyste.ms、HelloGitHub 与 V2EX / 即刻 / 知乎 / 公众号可直接粘贴的提交材料及发布前检查清单。

# 2026-12-03 · v16.1 · 修复筛选不生效

- 首页卡片 `.card` 自带 `display:flex`，覆盖了浏览器对 `hidden` 属性的默认隐藏，导致点类型/二级/场景/硬指标时计数在降、卡片却还在。补一条全局 `[hidden]{display:none!important}`，筛选现在真正隐藏不命中的条目（类型 1618 → 234、代码生成视频 8 条、Agent × 内容创作 4 条，均已实测）。
- 移除部署流水线里一次性的内容包应用步骤，`pack.url` 已删，流程回到常规 Checkout → 抓数据 → 构建 → 发布。

# 2026-12-03 · v16 · 档案页重排 + 多归属 + 中英/深浅主题

- 档案页按「是什么 → 能不能用 → 和谁比」重排：摘要后立刻给活跃度/许可/部署/文档/场景徽章与主按钮，「已知的坑」上提；删掉套话式「为什么在这里」、左栏重复推荐和 SPEC 的「返回目录」。
- 删掉恒为空的 STAR 7D / 30D 行（history 只有 1 份快照），改为有数据才渲染；SPEC 按热度 / 维护 / 许可与部署 / 归属分组。
- 新增「同类坐标」：同子分类前 5 条星数条形（HF 用 likes，不与 GitHub 混轴）、中位数、百分位、同类样本数；「高星但停更」提示（star ≥ 全站中位且 >365 天未提交）。样本 <3 条时只给文字，不画图。
- 新增「可比项目」：人工 `alt` 与自动同类合并到一个区块，分「直接替代 / 同类其他」，重合项只出现一次。
- 数据模型支持多归属：`also.types / also.subs / also.scenes`，构建期组合成完整 `types / subs / scenes` 且主分类置首；上限 1+2 类型、1+2 二级、1+1 场景。106 条加次归属（6.6%），修 33 条明显错分。
- 新增「生成媒体 / 代码生成视频」（Code-to-Video）：Remotion、Motion Canvas、Revideo、Editly、Manim、MoviePy 收录，HyperFrames 迁入；条目 1612 → 1618。
- 计数口径改为归属数：类型 1667、二级 1712、场景 1638，均大于项目总数；首页侧栏/chips/统计页均加口径说明。
- 新增 `?lang=en` 与 `?theme=light`，localStorage 记忆，页头 `EN` / `LIGHT` 按钮；浅色主题沿用零圆角、硬阴影、弱化扫描线；页头加 GitHub Star 入口。
- 新增 `scripts/validate_data.py`（1618 条 id 唯一、taxonomy 合法、归属上限、meta 一致）与 `scripts/apply_reclass.py`（补丁合并）。

# 2026-12-03 · v15.2 · 移除「编辑推荐」排序

- SORT 去掉「编辑推荐」，默认改为按星数降序；旧链接 `?sort=rec` 自动回落到星数。
- 保留 7 日增速、最近更新、名称三个排序。

# 2026-12-03 · v15 · 区分 Harness / ADE / 编排架构

- Agent 下新增 `Agent Harness`（10 条）与 `ADE / 工作台`（20 条），原 `编排框架` 改名 `编排架构`（77 条）；二级 39 → 41。
- Harness 迁入 DeepSeek Harness、Claude Agent SDK、Strands SDK、Flue、DeerFlow、smolagents、PydanticAI、nanocode、Antigravity SDK、RocketRide；它们是单 Agent 运行外壳，不再算编排架构。
- ADE / 工作台迁入 Stagewise、ThinkRail、OpenSumi、Void、Nezha、SideX、Kilo Code、OpenBitFun、cc-haha、Zeron、opcode、AionUi、Kun、PI-Desktop、Kandev、Theia、T3 Code、Paseo、thClaws、Plannotator；`编码与开发 Agent` 只留具体编码 Agent 与 IDE 编码插件。
- `多智能体` 保持独立；README 与关于页补了三个概念的分界：编排架构管怎么流转，Harness 管单 Agent 怎么跑，ADE 管在哪里建/跑/审。
- 只迁移了明确条目；编排架构里的低代码平台、记忆层、控制面没有在这次硬拆，避免为了整齐把边界项目塞错。
- 条目总数仍 1612，id 与详情页 URL 不变。

# 2026-12-02 · v14.1 · 筛选标签优化

- 场景、二级分类、侧栏类型/场景的计数改为分面计数：随当前类型、场景、硬指标和搜索词实时变化；零结果标签弱化。
- 二级分类行默认隐藏，选中类型后出现；筛选区改为三行全宽布局，二级分类不再挤成两行。
- 「质量」改名「硬指标」，避免把 star 和更新频率当成主观质量评分。
- 移动端标签行增加左右渐隐提示，当前选中标签自动滚入视野；390px 下无页面横向溢出。
- 顶部场景 chips、侧栏场景列表、二级分类三处计数保持一致语义。

# 2026-12-02 · v13.1 · 侧栏按场景浏览

- 首页侧栏增加「按类型 / 按场景」双视图：类型视图保留 8 类导航，场景视图列出 7 个使用场景与计数。
- 场景视图点选场景会清空类型/二级，切到纯场景浏览；切回类型视图后，场景筛选保留，可继续叠加类型与质量条件。
- 顶部场景 chips 与侧栏联动；URL 仍用 `?scene=` 表达场景，移动端侧栏改为「标签行 + 单行横滑」。
- 场景图标补齐；390px 移动端无横向溢出，当前选中项自动滚入视野。

# 2026-12-02 · v13 · 39 二级 + 数据一致性

- 二级 37 → 39：拆「评测与观测/安全与可观测」为「安全与红队」（28）与「可观测与追踪」（19）；拆「推理与训练/服务化与网关」为「推理服务与部署」（22）与「API 网关与路由」（32）。
- 服务化杂项外迁：LibreChat → Agent/个人助理；RocketRide、Memori、Memvid → Agent/编排框架；Metaflow → 分布式与数据；Helicone、OrcaReplay → 可观测与追踪；PrivateGPT → 检索与知识/RAG 框架；Gradio、GPTCache 留在推理服务侧。
- 统一 ASR 判据：whisper.cpp、faster-whisper、FunASR、SenseVoice，以及 ASR 优先的全栈工具 sherpa-onnx、ESPnet、GPA 共 7 条回迁「模型/语音识别」；TTS/克隆/音乐继续留在「生成媒体/语音音频」。
- 检索基准归位：MTEB、BEIR、VectorDBBench 从 RAG 框架迁「评测与观测/评测基准」；LIT 从微调与对齐迁「可观测与追踪」。
- 数据一致性：`meta.json` 清掉 7 条已删除条目的幽灵记录，count 1619 → 1612；`build.py` 增加 count 与条目总数、meta 与 entries 仓库集合的双重校验；`fetch_meta.py` 自动清理幽灵记录。
- 归位后的场景同步微调：LibreChat → 工作与生活，RocketRide / Memori / Memvid → 编程开发，PrivateGPT → 研究与分析；场景变为编程 400、研究 390、工作生活 166、模型部署 172。
- 条目总数保持 1612，id 与详情页 URL 不变。

# 2026-12-02 · v12 · 1612 条 + 使用场景

- 收录 **1612 条**，8 类型 / 37 二级不变，新增 7 个「使用场景」横切维度：编程开发 397、研究与分析 389、内容创作 281、模型与部署 177、工作与生活 165、学习与教学 115、数据与自动化 88。
- 按独立评估团队的结论修正分类：internet-court-skill / guizang-ppt-skill / huashu-design / kami 归 Skill；taskweaver 归编排框架；openserp 归爬虫与采集；casdoor 归服务化与网关；skillspector / skill-evaluator 归评测与观测；dev-browser 归浏览器操作；claude-code-templates / awesome-openclaw-skills / wshobson-agents / claude-cookbooks 归清单；composio 归 MCP 开发与生态；humanlayer 归编排框架；agent-governance-toolkit / artex-global 归安全与可观测。
- 修正数据：surya 与 surya-ocr 合并；neutts、vieneu-tts 移到语音音频；移出 appium、conductor、robotgo、spider-flow、cot-hub 等 5 条不含 AI 的通用项目，以及与 weekly 清单重复的 awesome-ai-tools。
- 新增 **72 条**：补覆盖缺口 52 条（Open WebUI、Eliza、Flowise、LobeChat、Cherry Studio、Tabby、Kimi CLI、OpenBB、GUI Agent 基线、HumanEval / MMLU / MMMU / GAIA、ControlNet / Fooocus / InstantID / FLUX.1-schnell / 3DGS、Elasticsearch / Pathway / Quivr 等），趋势榜与主题页 20 条（CLI-Anything、Plannotator、DeepSeek Harness、Hermes Agent、REA、Paperclip、Hyperframes、Superpowers 中文版等）。
- 场景维度接入首页筛选、URL `?scene=`、卡片角标、详情页 SPEC 与数据面板柱状图。

# 2026-12-02 · v11 · 浏览器操作 / 电脑操作拆到「工具与协议」

- 「浏览器操作」与「电脑操作」从 Agent 拆出，各成一个二级，归入「工具与协议」：浏览器操作 24 条、电脑操作 33 条。
- 顺带纠正少数放进来的通用 Agent：Agent Zero、Memoh、OpenAgent、cc-haha 回到 Agent 对应二级；autoMate 归 MCP 服务；Crawlee、闲鱼监控归爬虫与采集。
- Agent 357 → 297；工具与协议 258 → 318；全库仍 1547 条，二级 36 → 37。

# 2026-12-02 · v10 · 分类重构为 8 类

- 类型 12 → 8：**模型 / Agent / 工具与协议 / 检索与知识 / 推理与训练 / 评测与观测 / 生成媒体 / 清单**。
- **Agent** 吸收原「Agent 框架」「浏览器与操作」「开发工具」中的 Agent 形态：编排 75、多智能体 34、个人助理 29、编码与开发 Agent 91、浏览器与电脑操作 64、移动端 Agent 17、垂直与办公 Agent 47，共 357 条。
- MCP 与 Skill 合并为「工具与协议」，爬虫与采集从浏览器类挪入（22 条）；推理与网关、训练微调合并为「推理与训练」。
- 二级分类 50 → 36；条目 id 与详情页 URL 不变。
- 全库 1547 条，`scripts/migrate_v4.py` 可重复执行。

# 2026-12-02 · v10 · 分类重构为 8 类

- 12 类型 / 50 二级 → **8 类型 / 35 二级**。
- 把散在「Agent 框架 / 浏览器与操作 / 开发工具」里的 Agent 类项目合并为 **Agent**（379 条）：编排 75、多智能体 34、个人助理 29、编码与开发 Agent 91（编码 Agent 46 + AI IDE 15 + ADE 30）、浏览器与电脑操作 64、移动端与采集 39、垂直与办公 47。
- MCP 与 Skill 合并为 **工具与协议**（236）；推理与网关、训练微调合并为 **推理与训练**（200）；检索增强改名 **检索与知识**；「清单」二级收成 3 个。
- 迁移 1125 条，0 条非法类型；条目 id 与详情页 URL 不变。

# 2026-12-02 · v9 · 1547 条（HF 模型 80 条）

- 新增 **77 条** Hugging Face 开放权重模型（第三批 HF 候选 80 条，3 条与既有 GitHub 条目重复已剔除）。
- HF 条目累计 80 条，覆盖 DeepSeek V4-Pro/V3.2、Kimi K2、Qwen3.8-2.4T、GLM-5.2、Llama 3.3、Gemma 3/4、gpt-oss、FLUX、SD3.5、Wan、LTX、Whisper、Kokoro、BGE 等官方权重。
- 合并时统一 `alt` 为 repo 字符串并全库校验，0 条悬空。
- 全库 **1547 条**。

# 2026-12-01 · v8 · 1470 条 + Hugging Face 模型

- 新增 **250 条**（第三批）：逐条独立核验 HTTP 200 / star ≥1000 / 未归档，250/250 通过，与 1217 条基线零重复。
- 新增 **Hugging Face 条目支持**：模型条目可无 GitHub 仓库，`source: hf`，元数据走 HF API（点赞 / 下载量 / 最后更新 / 许可），卡片显示 ♥，详情页显示下载量与模型卡直链。
- 首批 HF 模型：DeepSeek-V4.1-Flash、Kimi K3、Qwen3.8-27B（均按模型卡核实参数与许可）。
- 全库 **1470 条**；`fetch_meta.py` 跳过 HF 条目并保留其元数据，新增 `fetch_hf.py` 专抓 HF。

# 2026-12-01 · v7 · 扩到 1217 条

- 新增 **249 条**（第二批）：候选池 6,489 → 逐条核验 1,307 → 收录 249，全部 star ≥1000、HTTP 200、未归档，与 968 条基线零重复。
- 全库 **1217 条**，12 类型 / 50 二级分类；Logo 覆盖全部 owner，`meta.json` 覆盖 1217。
- 修数据：`alt` 备选引用统一按 repo 匹配并全量校验，1217 条中 1076 条有有效备选，0 条悬空。
- 修摘要：36 条超过 58 字的摘要压到 58 字内，其中 10 条重新撰写；全库 0 条超长。
- 性能：卡片加 `content-visibility:auto`（首屏只渲染可见区域），清掉已废弃的状态徽章 CSS。

# 2026-12-01 · v6 · 扩到 968 条

- 新增 **245 条**（第一批）：候选池 5,625 → 逐条核验 1,242 → 收录 245，全部 star ≥1000、HTTP 200、未归档。
- 全库 **968 条**，12 类型 / 50 二级分类；Logo 覆盖 751/751 个 owner。
- 剔除 5 条与存量重复的候选（a2a、new-api、one-api、higress、helicone），未计入。
- 新增 `scripts/fetch_meta_inc.py`：只补 meta 缺失仓库，245 个约 4 分钟，失败自动重试一轮。
- 榜单（日/周/月）暂停推进，`d1/d7/d30` 仍为空。

# 2026-12-01 更新

- 条目扩到 **723**：新增 385 条，全部 star ≥1000、仓库可访问、未归档、与原 338 条零重复。
- 分类体系升到 v3：拆开臃肿的「Agent 协议」——**MCP**（服务 / 开发 / 生态）与 **Skill 与协议** 各自成类；「AI 网关」并入「推理与网关」。12 个类型、50 个二级分类。
- 删掉「生产 / 有坑 / 观察 / 归档」标签：卡片、详情页、数据面板全部移除，改成陈述事实（star、最后提交、许可、坑）。
- 筛选换成客观口径：**近 30 天更新 / 1 万星以上 / 上过榜 TOP 30**；收录门槛降到 **1000 star**。
- 移动端标题自适应，不再被裁；版本号 v3.0。

# 2026-11-30 更新

- 条目从 131 扩到 **338**：新增 207 个仓库，全部联网核验（仓库可访问、无归档、star 达标）。
- 信息架构定格为 12 个类型 + 二级分类；筛选只留「生产可用 / 2 万星以上 / 上过日周月增速榜 TOP 30」。
- 每条项目加了 Logo（构建时抓 GitHub 头像，缺失回落内置图标）。
- 开源模型条目直挂 Hugging Face / ModelScope 权重入口。
- 档案页有了 star 的 7 日 / 30 日变化，数据面板出日榜、周榜、月榜 TOP 30。
- 修了 `fetch_meta.py` 把 `data/history.json` 当条目读取的问题。
