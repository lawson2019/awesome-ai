#!/usr/bin/env python3
"""v12：按独立评估团队的结论修正分类，并补入趋势榜 / 主题页 / 覆盖缺口。

- 修正 6 条明确的类型错位，以及 Skill / 合集 / 浏览器能力等边界条目。
- 移出 5 条不含 AI 的通用项目与 1 条重复仓库。
- 补入 72 条通过 star / 许可 / 更新度核验的新项目。
- 对已知场景误判做人工覆盖。

只改数据，不碰模板；运行后重建 dist。
"""
from __future__ import annotations

import glob
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# id -> (type, sub)
MOVE = {
    "internet-court-skill": ("工具与协议", "Skill"),
    "taskweaver": ("Agent", "编排框架"),
    "openserp": ("工具与协议", "爬虫与采集"),
    "casdoor": ("推理与训练", "服务化与网关"),
    "skillspector": ("评测与观测", "安全与可观测"),
    "skill-evaluator": ("评测与观测", "评测框架"),
    "guizang-ppt-skill": ("工具与协议", "Skill"),
    "huashu-design": ("工具与协议", "Skill"),
    "kami": ("工具与协议", "Skill"),
    "claude-code-templates": ("清单", "垂直清单"),
    "awesome-openclaw-skills": ("清单", "垂直清单"),
    "wshobson-agents": ("清单", "垂直清单"),
    "claude-cookbooks": ("清单", "垂直清单"),
    "dev-browser": ("工具与协议", "浏览器操作"),
    "local-file-organizer": ("Agent", "个人助理"),
    "composio": ("工具与协议", "MCP 开发与生态"),
    "humanlayer": ("Agent", "编排框架"),
    "agent-governance-toolkit": ("评测与观测", "安全与可观测"),
    "artex-global": ("评测与观测", "安全与可观测"),
    "surya-ocr": ("检索与知识", "文档解析"),
    "neutts": ("生成媒体", "语音音频"),
    "vieneu-tts": ("生成媒体", "语音音频"),
}

# 不含 AI 的通用项目 / 重复仓库 / 同主题双收录
DELETE = {
    "appium",          # 通用 WebDriver，无 LLM/Agent
    "conductor",       # 通用工作流引擎
    "robotgo",         # 通用桌面自动化库
    "spider-flow",     # 纯规则爬虫平台，已停更
    "cot-hub",         # 静态跑分镜像，上游已失效
    "surya",           # 与 surya-ocr 同一仓库改名前后
    "awesome-ai-tools",  # 与 awesome-ai-tools-weekly 同主题
}

# 已知场景误判：只覆盖明确的，不重跑全量关键词
SCENE = {
    "ponytail": "编程开发",
    "replica-skill": "编程开发",
    "unslop": "编程开发",
    "skills-cli": "编程开发",
    "agentic-awesome-skills": "学习与教学",
    "claude-subagents": "学习与教学",
    "claude-code-templates": "编程开发",
    "awesome-openclaw-skills": "学习与教学",
    "wshobson-agents": "学习与教学",
    "claude-cookbooks": "学习与教学",
    "dev-browser": "数据与自动化",
    "local-file-organizer": "工作与生活",
    "composio": "编程开发",
    "humanlayer": "编程开发",
    "agent-governance-toolkit": "模型与部署",
    "obsidian-wiki": "研究与分析",
    "mcp-12306": "工作与生活",
    "next-ai-drawio": "工作与生活",
    "drawio-mcp": "工作与生活",
    "llm4decompile": "编程开发",
    "aingdesk": "工作与生活",
    "claude-obsidian": "工作与生活",
    "scientific-agent-skills": "研究与分析",
    "skill-evaluator": "研究与分析",
    "skillspector": "编程开发",
    "claude-seo": "工作与生活",
    "ui-ux-pro-max": "内容创作",
    "designer-skills": "内容创作",
    "stitch-skills": "内容创作",
    "taste-skill": "内容创作",
    "emilkowalski-skills": "编程开发",
    "impeccable": "编程开发",
    "appllama-skills": "编程开发",
    "bama": "编程开发",
    "rust-anything-skill": "编程开发",
    "autoprompt-skill": "编程开发",
    "darwin-skill": "编程开发",
    "skill-seekers": "编程开发",
    "microsoft-skills": "编程开发",
    "aws-agent-toolkit": "编程开发",
    "agentskills-spec": "编程开发",
    "superpowers": "编程开发",
    "humanizer": "内容创作",
    "chinese-novelist-skill": "内容创作",
    "vox-director": "内容创作",
    "lanshu-presenter-video": "内容创作",
    "ffmpeg-skill": "内容创作",
    "stickman-video-director": "内容创作",
    "logo-design-skill": "内容创作",
    "ip-as-logo-skill": "内容创作",
    "ian-xiaohei": "内容创作",
    "md2wechat-skill": "内容创作",
    "rea-video-skill": "内容创作",
    "diagram-design": "工作与生活",
    "lieflat-charts-skill": "工作与生活",
    "last30days-skill": "研究与分析",
    "aris-research-skills": "研究与分析",
    "supervisor-skills": "研究与分析",
    "pm-skills": "工作与生活",
    "marketing-skills": "工作与生活",
    "patent-disclosure-skill": "工作与生活",
    "serenity-skill": "工作与生活",
    "day-trader-skill": "工作与生活",
    "zhangxuefeng-skill": "工作与生活",
    "founder-skill": "工作与生活",
    "agency-agents-zh": "编程开发",
    "obsidian-skills": "工作与生活",
    "book-to-skill": "编程开发",
    "refly-skills-builder": "编程开发",
    "autoharness": "编程开发",
    "yao-meta-skill": "编程开发",
    "prompt-master": "工作与生活",
    "vibe-skills": "编程开发",
    "agent-skills-platform": "编程开发",
    "baoyu-skills": "工作与生活",
    "alirezarezvani-skills": "工作与生活",
    "claude-skills-zh": "学习与教学",
    "anthropic-skills": "工作与生活",
    "claude-trading-skills": "工作与生活",
    "security-audit-skill": "编程开发",
    "instagram-agent-skill": "内容创作",
    "modern-web-guidance": "编程开发",
    "cursor-plugins": "编程开发",
    "cli-anything": "数据与自动化",
    "plannotator": "编程开发",
    "ecc": "编程开发",
    "deepseek-harness": "编程开发",
    "hermes-agent": "编程开发",
    "rea": "编程开发",
    "paperclip": "工作与生活",
    "open-design": "内容创作",
    "archify": "编程开发",
    "openmausbot": "数据与自动化",
    "bytebot": "数据与自动化",
    "superpowers-zh": "编程开发",
    "surya-ocr": "研究与分析",
    "neutts": "内容创作",
    "vieneu-tts": "内容创作",
    "internet-court-skill": "工作与生活",
    "taskweaver": "编程开发",
    "openserp": "数据与自动化",
    "casdoor": "模型与部署",
    "hunyuan-large": "研究与分析",
    "llama-4-scout": "研究与分析",
    "encodec": "内容创作",
}

# 紧凑表：id|name|zh|repo|type|sub|summary|tags|host|doclang|notes|scene
NEW = """
qwen3-embedding-8b|Qwen3-Embedding-8B|Qwen3 8B 嵌入模型|Qwen/Qwen3-Embedding-8B|模型|嵌入与重排|阿里 Qwen3 嵌入系列 8B 版本，多语言检索与排序表现强，支持 100+ 语言和长文本。|嵌入,重排,多语言,8B|yes|双语|8B 显存占用高，轻量场景选 0.6B/4B。|研究与分析
e5-large-v2|E5-Large-v2|多语言检索嵌入|intfloat/e5-large-v2|模型|嵌入与重排|经典多语言检索嵌入模型，query/passage 前缀用法简单，长期作为 RAG 基线。|嵌入,多语言,检索,RAG|yes|英文|1024 维，长文本要切块；新项目可优先 bge-m3 或 Qwen3-Embedding。|研究与分析
hunyuan-large|Hunyuan-Large|腾讯混元大模型|tencent/Hunyuan-Large|模型|LLM|腾讯开源的 389B MoE 语言模型，激活 52B，中文与长文本能力突出。|MoE,中文,长文本,389B|yes|双语|权重体量大，需要多卡推理。|模型与部署
llama-4-scout|Llama 4 Scout|Llama 4 小尺寸 MoE|meta-llama/Llama-4-Scout-17B-16E-Instruct|模型|LLM|Meta Llama 4 系列的 17B 激活 MoE 模型，原生多模态，支持超长上下文。|MoE,多模态,长上下文,Meta|yes|英文|许可对月活有门槛，商用前核对。|模型与部署
fooocus|Fooocus|开箱即用 SDXL 界面|lllyasviel/Fooocus|生成媒体|图像生成|开箱即用的 SDXL 图像生成界面，自动优化参数，低显存也能跑。|SDXL,文生图,低显存,界面|yes|双语|更新放缓，偏消费级而非生产管线。|内容创作
controlnet|ControlNet|扩散模型结构控制|lllyasviel/ControlNet|生成媒体|图像生成|用姿态、深度、边缘等条件控制扩散模型构图，是 SD 控制生态的基础。|可控生成,姿态,深度,SDXL|yes|英文|需要搭配 SD/SDXL 权重与控制图。|内容创作
instantid|InstantID|单图人脸身份保持|InstantID/InstantID|生成媒体|图像生成|基于 InsightFace 与 SDXL 的单图身份保持，换风格不换人。|人脸,身份保持,SDXL,单图|yes|英文|依赖人脸检测，显存要求较高。|内容创作
photomaker|PhotoMaker|腾讯人像定制|TencentARC/PhotoMaker|生成媒体|图像生成|堆叠多张 ID 图定制人像，支持风格化与多身份混合。|人像,身份定制,风格化,腾讯|yes|双语|与 InstantID 场景重叠，按风格选型。|内容创作
sd-webui-forge|SD WebUI Forge|SD WebUI 优化分支|lllyasviel/stable-diffusion-webui-forge|生成媒体|图像生成|Stable Diffusion WebUI 的性能优化分支，启动快、显存占用低，兼容主流插件。|SD,WebUI,低显存,插件|yes|双语|插件兼容性偶有差异，重插件环境先测。|内容创作
flux1-schnell|FLUX.1 Schnell|快速文生图模型|black-forest-labs/FLUX.1-schnell|生成媒体|图像生成|Black Forest Labs 的 12B 整流流模型，4 步出图，Apache-2.0 可商用。|文生图,FLUX,少步,商用|yes|英文|画质略逊 dev，适合低延迟场景。|内容创作
gaussian-splatting|Gaussian Splatting|3D 高斯泼溅重建|graphdeco-inria/gaussian-splatting|生成媒体|3D 与数字人|用多视角照片重建实时可渲染的 3D 高斯场景，3DGS 的开山实现。|3DGS,重建,实时渲染,NeRF|yes|英文|需要 COLMAP 与 NVIDIA GPU。|内容创作
instantmesh|InstantMesh|单图生成 3D 网格|TencentARC/InstantMesh|生成媒体|3D 与数字人|单张图片生成 3D 网格，结合多视图扩散与稀疏视图重建。|图生3D,网格,多视图,腾讯|yes|英文|拓扑与贴图质量有限，适合快速原型。|内容创作
audiocraft|AudioCraft|Meta 音频生成工具箱|facebookresearch/audiocraft|生成媒体|语音音频|MusicGen/AudioGen 音频生成工具箱，文本生成音乐、音效与短音频。|音乐生成,音效,AudioGen,MusicGen|yes|英文|商用前看模型卡与训练数据版权。|内容创作
piper-tts|Piper|端侧神经 TTS|rhasspy/piper|生成媒体|语音音频|轻量本地神经 TTS，树莓派可跑，多语言音色丰富。|TTS,端侧,多语言,树莓派|yes|英文|音质偏机械，适合离线播报。|内容创作
encodec|Encodec|神经音频编解码|facebookresearch/encodec|生成媒体|语音音频|Meta 高压缩神经音频编解码器，常用于音频生成与语音模型的 token 化。|音频编解码,压缩,Token,Meta|yes|英文|是底层组件，不是成品 TTS。|模型与部署
elasticsearch|Elasticsearch|分布式搜索与向量检索|elastic/elasticsearch|检索与知识|向量库|老牌分布式搜索引擎，支持 BM25 与 kNN 向量混合检索，RAG 生产常用。|搜索引擎,BM25,向量检索,混合检索|yes|双语|运维重，轻量场景用 Qdrant 或 pgvector。|研究与分析
pathway|Pathway|流式 RAG 数据管道|pathwaycom/pathway|检索与知识|RAG 框架|流式数据处理框架，RAG 管道可增量更新，适合实时知识库。|流式,RAG,实时,数据管道|yes|英文|学习曲线陡，团队要有数据工程能力。|研究与分析
quivr|Quivr|开源第二大脑|QuivrHQ/quivr|检索与知识|RAG 框架|开源个人第二大脑，接入文档与网页构建可对话知识库。|第二大脑,知识库,RAG,个人|yes|英文|偏个人使用，企业权限与多租户较弱。|研究与分析
pdf-extract-kit|PDF-Extract-Kit|PDF 解析工具箱|opendatalab/PDF-Extract-Kit|检索与知识|文档解析|版面检测、公式/表格/OCR 一体的 PDF 解析工具箱，适合论文与扫描件。|PDF,版面分析,公式,OCR|yes|双语|流程长、依赖多，先小样本验证。|研究与分析
open-webui|Open WebUI|自托管 LLM 对话台|open-webui/open-webui|Agent|个人助理|最流行的自托管 LLM 对话界面，多模型、RAG、工具与权限一应俱全。|自托管,对话界面,多模型,RAG|yes|双语|功能多、资源占用高，生产要配鉴权。|工作与生活
bentoml|BentoML|模型服务化框架|bentoml/BentoML|推理与训练|服务化与网关|把模型打包成可部署 API 的服务框架，支持批处理、GPU 与自动扩缩。|模型服务,API,GPU,部署|yes|英文|平台化能力要配生态，轻量服务可先用 FastAPI。|模型与部署
seldon-core|Seldon Core|K8s 模型推理平台|seldonio/seldon-core|推理与训练|服务化与网关|Kubernetes 上的模型推理平台，支持多框架、A/B 与可观测。|Kubernetes,推理平台,AB测试,可观测|yes|英文|偏企业，集群与运维成本高。|模型与部署
mediapipe|MediaPipe|端侧多媒体 ML 管道|google-ai-edge/mediapipe|推理与训练|端侧推理|Google 端侧 ML 管道，手势、姿态、人脸与 LLM 推理开箱即用，移动与 Web 都能跑。|端侧,视觉,手势,移动端|yes|英文|自定义模型要转换，复杂模型受限。|模型与部署
optimum|Optimum|HF 硬件加速导出|huggingface/optimum|推理与训练|推理引擎|Hugging Face 官方优化库，把 Transformers 模型导出到 ONNX、TensorRT、OpenVINO 等后端。|推理优化,ONNX,TensorRT,OpenVINO|yes|英文|各后端差异大，按目标硬件选。|模型与部署
hf-datasets|HF Datasets|数据集加载与流式处理|huggingface/datasets|推理与训练|分布式与数据|Hugging Face 数据集加载与流式处理库，几行代码接上数万公开数据集。|数据集,流式,预处理,HuggingFace|yes|英文|大文件要配缓存，商用看数据集许可。|研究与分析
stanford-alpaca|Stanford Alpaca|指令微调复现|tatsu-lab/stanford_alpaca|推理与训练|微调与对齐|Stanford Alpaca 指令微调复现，52k 合成指令数据与训练脚本，开启低成本对齐潮流。|指令微调,合成数据,LLaMA,教学|yes|英文|数据与模型已过时，作教学与基线参考。|研究与分析
eliza|Eliza|多 Agent 运行时|elizaOS/eliza|Agent|编排框架|面向社交与自主 Agent 的多 Agent 运行时，插件、记忆与链上能力齐全。|多Agent,运行时,插件,社交|yes|英文|生态偏加密与社交，企业场景需评估。|编程开发
flowise|Flowise|低代码 Agent 编排|FlowiseAI/Flowise|Agent|编排框架|拖拽式 LLM/Agent 流程编排，节点覆盖模型、工具、RAG 与条件分支。|低代码,可视化,LLM,工作流|yes|双语|复杂逻辑仍要写代码，版本升级注意迁移。|编程开发
copilotkit|CopilotKit|应用内 Agent UI 框架|CopilotKit/CopilotKit|Agent|编排框架|把 Agent 对话、工具调用与状态同步嵌进 React 应用的 UI 与运行时框架。|React,Agent UI,应用集成,SDK|yes|英文|前端耦合较深，非 React 栈要另选。|编程开发
vercel-ai-sdk|Vercel AI SDK|TS Agent 应用底座|vercel/ai|Agent|编排框架|TypeScript 侧 Agent、工具调用与流式输出的统一 SDK，前端 Agent 应用常用底座。|TypeScript,SDK,流式,工具调用|yes|英文|偏应用层，复杂编排要配其他框架。|编程开发
lobe-chat|LobeChat|开源聊天助手|lobehub/lobe-chat|Agent|个人助理|现代开源聊天助手，多模型、插件、知识库与角色市场一体。|聊天助手,多模型,插件,知识库|yes|双语|功能多，部署资源与配置成本不低。|工作与生活
cherry-studio|Cherry Studio|中文桌面 AI 客户端|CherryHQ/cherry-studio|Agent|个人助理|中文桌面 AI 助手客户端，聚合多模型、知识库、MCP 与写作场景。|桌面,中文,多模型,MCP|yes|中文|桌面客户端，团队协作与权限较弱。|工作与生活
tabby|Tabby|自托管编码助手|TabbyML/tabby|Agent|编码与开发 Agent|可自托管的 AI 编码助手，提供 IDE 补全、聊天与仓库上下文。|自托管,代码补全,IDE,私有化|yes|双语|模型与 GPU 要自备，补全质量看仓库规模。|编程开发
kimi-cli|Kimi CLI|月之暗面终端编码 Agent|MoonshotAI/kimi-cli|Agent|编码与开发 Agent|Moonshot 官方终端编码 Agent，支持长上下文代码理解与工具调用。|终端,编码Agent,长上下文,国产|yes|双语|依赖 Kimi 服务，离线场景另选。|编程开发
appagent|AppAgent|手机 GUI Agent 基线|mnotgod96/AppAgent|Agent|移动端 Agent|让多模态模型直接操作手机 App 的学术与工程基线，支持探索与回放。|移动端,GUI,多模态,基线|yes|英文|依赖 ADB 与模拟器，稳定性有限。|数据与自动化
openbb|OpenBB|开源投研分析平台|OpenBB-finance/OpenBB|Agent|垂直与办公 Agent|开源金融数据与研究平台，聚合行情、基本面与宏观数据，可接 AI 分析。|金融,投研,数据平台,行情|yes|英文|数据源许可各异，商用要逐项核对。|工作与生活
julep|Julep|可持久化多 Agent 编排|Julep-ai/julep|Agent|多智能体|带持久状态、可回放与定时触发的多 Agent 编排框架。|多Agent,持久化,回放,工作流|yes|英文|概念多，简单任务会显得重。|编程开发
stripe-agent-toolkit|Stripe Agent Toolkit|Stripe 支付 Agent 工具包|stripe/agent-toolkit|工具与协议|MCP 服务|Stripe 官方支付域 Agent 工具包，封装客户、账单、支付链接等 API 为工具。|支付,Stripe,官方,MCP|yes|英文|涉及真实资金，先在测试模式验证。|数据与自动化
midscene|Midscene.js|自然语言 Web 自动化|web-infra-dev/midscene|工具与协议|浏览器操作|用自然语言驱动浏览器与 UI 自动化，字节系开源，支持断言与可视化报告。|浏览器,自然语言,UI自动化,字节|yes|双语|复杂页面要配选择器与重试。|数据与自动化
webvoyager|WebVoyager|端到端 Web Agent 基线|MinorJerry/WebVoyager|工具与协议|浏览器操作|用真实网站评测端到端 Web Agent 的经典基线，覆盖多站点任务。|WebAgent,评测,浏览器,基线|yes|英文|依赖外部网站，复现要固定环境。|数据与自动化
self-operating-computer|Self-Operating Computer|视觉键鼠闭环|OthersideAI/self-operating-computer|工具与协议|电脑操作|让多模态模型看屏幕、动键鼠完成桌面任务的早期开源实现。|ComputerUse,视觉,键鼠,桌面|yes|英文|稳定性与安全边界有限，适合实验。|数据与自动化
human-eval|HumanEval|代码生成评测基准|openai/human-eval|评测与观测|评测基准|OpenAI 函数级代码生成基准，pass@k 的事实标准，后续衍生大量变体。|代码评测,pass@k,函数级,基准|yes|英文|题目少且污染风险高，配合 EvalPlus 使用。|研究与分析
mmlu|MMLU|通用知识评测基准|cais/mmlu|评测与观测|评测基准|57 学科多选题综合知识基准，长期作为 LLM 通用能力对照。|综合知识,多选题,基准,英文|yes|英文|饱和与污染问题明显，看新基准补充。|研究与分析
mmmu|MMMU|多模态大学级推理|MMMU/MMMU|评测与观测|评测基准|大学级多学科多模态理解与推理基准，覆盖图表、公式与图像。|多模态,推理,大学级,基准|yes|英文|难度高，模型间差距要看分学科。|研究与分析
gaia|GAIA|通用 Agent 基准|gaia-benchmark/GAIA|评测与观测|评测基准|面向通用助手与工具使用的 Agent 基准，题目贴近真实信息检索与操作。|Agent,工具使用,基准,真实任务|yes|英文|需联网与工具环境，评测成本高。|研究与分析
llm-guard|LLM Guard|LLM 输入输出防护|protectai/llm-guard|评测与观测|安全与可观测|开源 LLM 安全库，覆盖输入过滤、脱敏、提示注入与输出审查。|安全,Guardrail,脱敏,注入检测|yes|英文|规则型防护有漏报，生产要分层。|模型与部署
rebuff|Rebuff|提示注入检测|protectai/rebuff|评测与观测|安全与可观测|提示注入检测与自加固库，多检测器组合识别恶意输入。|提示注入,安全,检测,红队|yes|英文|检测器可被绕过，不能单独当防线。|模型与部署
awesome-chatgpt-prompts|Awesome ChatGPT Prompts|提示词清单|f/awesome-chatgpt-prompts|清单|综合清单|头部提示词合集，覆盖角色扮演、写作、编程与工作效率场景。|提示词,合集,角色,效率|yes|英文|质量参差，按场景筛选后再用。|学习与教学
awesome-machine-learning|Awesome Machine Learning|经典 ML 资源清单|josephmisiti/awesome-machine-learning|清单|综合清单|跨语言、跨框架的机器学习资源大清单，覆盖经典 ML 与 AI 工具。|机器学习,资源,清单,跨语言|yes|英文|偏传统 ML，LLM 内容需另找。|学习与教学
llm101n|LLM101n|从零构建 LLM 课程|karpathy/LLM101n|清单|中文与路线|Karpathy 的 LLM 从零教学系列，按章节构建小型语言模型。|课程,从零,教学,LLM|yes|英文|以英文为主，适合有编程基础。|学习与教学
google-genai-samples|Google GenAI Samples|谷歌生成式 AI 示例|GoogleCloudPlatform/generative-ai|清单|垂直清单|Google Cloud 官方生成式 AI 教程与可运行示例，覆盖 Gemini、Vertex 与 RAG。|Google,Gemini,示例,教程|yes|英文|绑定 GCP 服务，部分示例要配额。|学习与教学
nvidia-genai-examples|NVIDIA GenAI Examples|NVIDIA 生成式 AI 示例|NVIDIA/GenerativeAIExamples|清单|垂直清单|NVIDIA 官方 GenAI 参考实现，覆盖 RAG、微调与 NIM 部署。|NVIDIA,NIM,RAG,参考实现|yes|英文|依赖 NVIDIA 硬件与容器环境。|学习与教学
langchain-academy|LangChain Academy|LangChain 官方课程|langchain-ai/langchain-academy|清单|中文与路线|LangChain 官方课程仓库，覆盖 LangGraph、Agent 与 RAG 实战。|LangChain,课程,LangGraph,实战|yes|英文|以英文为主，版本迭代快。|学习与教学
cli-anything|CLI-Anything|让软件变成 Agent 原生 CLI|HKUDS/CLI-Anything|工具与协议|电脑操作|把任意 CLI 软件封装成 Agent 可调用的原生工具，配套 CLI-Hub 索引。|CLI,Agent原生,工具封装,Hub|yes|英文|封装质量看原 CLI 的交互设计。|数据与自动化
cursor-plugins|Cursor Plugins|Cursor 插件规范与官方插件|cursor/plugins|工具与协议|Skill|Cursor 插件规范与官方插件集合，把编辑器能力打包给 Agent。|Cursor,插件,规范,官方|yes|英文|绑定 Cursor 生态。|编程开发
plannotator|Plannotator|Agent 计划评审工作台|backnotprop/plannotator|Agent|编码与开发 Agent|面向编码 Agent 的计划、批注、代码评审与反馈工作台。|计划评审,代码评审,协作,Agent|yes|英文|要接入现有 Agent 流程才发挥价值。|编程开发
modern-web-guidance|Modern Web Guidance|给编码 Agent 的 Web 规范|GoogleChrome/modern-web-guidance-src|工具与协议|Skill|把最新 Web 最佳实践做成编码 Agent 可读的技能与规范。|Web,规范,最佳实践,Chrome|yes|英文|偏前端，更新跟随 Chrome 文档。|编程开发
claude-trading-skills|Claude Trading Skills|股票交易技能包|tradermonty/claude-trading-skills|工具与协议|Skill|面向股票投资者的技能集，覆盖行情分析、技术图表、经济日历与选股。|交易,股票,技术分析,技能|yes|英文|不构成投资建议，实盘前充分回测。|工作与生活
hallmark|Hallmark|反 AI 味设计技能|Nutlope/hallmark|工具与协议|Skill|面向 Claude Code、Cursor、Codex 的反 AI 味设计技能，提升界面质感。|设计,反AI味,UI,技能|yes|英文|主观审美强，按品牌规范调整。|内容创作
security-audit-skill|Security Audit Skill|多阶段安全审计技能|cloudflare/security-audit-skill|工具与协议|Skill|Cloudflare 开源的多阶段安全审计技能，产出可机器校验的发现。|安全审计,漏洞,技能,Cloudflare|yes|英文|需配合代码库与威胁模型。|编程开发
instagram-agent-skill|Instagram Agent Skill|Instagram 运营技能包|Jakeschincariol/instagram-agent-skill|工具与协议|Skill|13 个 Instagram 运营技能，覆盖爆款钩子、选题研究、文案检查与去 AI 味。|Instagram,社媒,运营,技能|yes|英文|平台接口与规则变动会影响效果。|内容创作
hyperframes|Hyperframes|开源 AI 视频编辑器|heygen-com/hyperframes|生成媒体|视频生成|HeyGen 开源 AI 视频编辑器，用 HTML 描述画面并渲染 MP4，可改拍已有素材。|视频编辑,HTML,MP4,HeyGen|yes|英文|渲染管线较重，复杂项目要调优。|内容创作
ecc|ECC|Agent 运行框架优化系统|affaan-m/ECC|工具与协议|Skill|为 Claude Code、Codex、Cursor 等编码 Agent 提供技能、记忆、安全与研究流程的增强框架。|Agent框架,技能,记忆,安全|yes|英文|概念多，先小范围接入。|编程开发
deepseek-harness|DeepSeek Harness|插件化 Agent 运行框架|deepseek-ai/deepseek-harness|Agent|编排框架|DeepSeek 官方插件化 Agent 运行框架，强调一切皆插件与可组合。|DeepSeek,插件化,Agent运行时,官方|yes|双语|生态较新，文档与示例在补。|编程开发
hermes-agent|Hermes Agent|可成长 Agent 框架|NousResearch/hermes-agent|Agent|编排框架|Nous Research 的 Agent 框架，强调记忆、技能与随使用持续成长。|Agent,记忆,技能,成长|yes|英文|需长期使用才体现记忆优势。|编程开发
rea|REA|Agent 逆向工程|morluto/rea|工具与协议|电脑操作|用 Agent 从 App 行为一路逆向到原生二进制，覆盖抓包、反编译与动态调试。|逆向,反编译,二进制,Agent|yes|英文|仅用于授权目标，注意法律边界。|编程开发
paperclip|Paperclip|团队 Agent 管理台|paperclipai/paperclip|Agent|编排框架|开源团队 Agent 管理应用，统一分配、监督与追踪多个工作 Agent。|Agent管理,团队,协作,监督|yes|英文|偏团队流程，个人使用会重。|工作与生活
open-design|Open Design|协作式 AI 设计工作台|nexu-io/open-design|生成媒体|图像生成|本地优先的协作 AI 设计工作台，生成动效、原型、网站、演示与图像视频。|设计,协作,原型,本地优先|yes|英文|功能面广，深度设计仍要专业工具。|内容创作
archify|Archify|代码到架构图技能|tt-a1i/archify|工具与协议|Skill|把想法、计划或代码库转成交互式架构图与一页纸说明，支持 10 种图型。|架构图,可视化,PR讲解,技能|yes|英文|图的质量取决于输入代码结构。|编程开发
openmausbot|OpenMausBot|带虚拟机的 Bot 平台|milind-soni/OpenMausBot|工具与协议|电脑操作|给 Bot 一台可用虚拟机的开源平台，支持桌面操作与任务执行。|Bot,虚拟机,桌面,自动化|yes|英文|隔离与安全策略要自行加固。|数据与自动化
bytebot|Bytebot|自托管桌面 Agent|bytebot-ai/bytebot|工具与协议|电脑操作|在容器化 Linux 桌面里用自然语言完成电脑任务的自托管 Agent。|桌面Agent,容器,自托管,ComputerUse|yes|英文|项目更新放缓，生产需评估维护度。|数据与自动化
superpowers-zh|Superpowers ZH|Superpowers 中文增强版|jnMetaCode/superpowers-zh|工具与协议|Skill|Superpowers 的中文增强版，汉化核心技能并补充中国场景原创技能。|中文,Superpowers,技能,编程|yes|中文|跟随上游更新，注意版本差异。|编程开发
"""


def file_for(t: str, s: str) -> str:
    if t == "模型":
        return "models.json"
    if t == "Agent":
        if s == "编码与开发 Agent":
            return "devtools.json"
        return "agents.json"
    if t == "工具与协议":
        if s == "Skill":
            return "skills.json"
        if s in {"MCP 服务", "MCP 开发与生态"}:
            return "mcp.json"
        if s == "交互协议":
            return "protocol.json"
        return "browser.json"
    if t == "检索与知识":
        return "rag.json"
    if t == "推理与训练":
        return "training.json" if s in {"微调与对齐", "分布式与数据"} else "infra.json"
    if t == "评测与观测":
        return "eval.json"
    if t == "生成媒体":
        return "media.json"
    return "lists.json"


def parse_new() -> list[dict]:
    rows = []
    for line in NEW.strip().splitlines():
        parts = line.split("|")
        if len(parts) != 12:
            raise SystemExit(f"bad row ({len(parts)}): {line[:80]}")
        i, name, zh, repo, typ, sub, summary, tags, host, lang, notes, scene = parts
        rows.append({
            "id": i, "name": name, "zh": zh, "repo": repo, "type": typ, "sub": sub,
            "summary": summary, "tags": [x for x in tags.split(",") if x],
            "host": host, "doclang": lang, "notes": notes, "alt": [], "scene": scene,
        })
    return rows


def main() -> None:
    new_rows = parse_new()
    existing = {}
    files = {}
    for path in sorted(DATA.glob("*.json")):
        if path.name in {"meta.json", "history.json"}:
            continue
        rows = json.loads(path.read_text(encoding="utf-8"))
        files[path] = rows
        for r in rows:
            existing[r["id"]] = r

    dup = [r["id"] for r in new_rows if r["id"] in existing]
    if dup:
        raise SystemExit(f"duplicate ids: {dup}")

    removed = 0
    for path, rows in files.items():
        out = []
        for r in rows:
            if r["id"] in DELETE:
                removed += 1
                continue
            if r["id"] in MOVE:
                r["type"], r["sub"] = MOVE[r["id"]]
            if r["id"] in SCENE:
                r["scene"] = SCENE[r["id"]]
            out.append(r)
        files[path] = out

    for r in new_rows:
        target = DATA / file_for(r["type"], r["sub"])
        files.setdefault(target, []).append(r)

    for path, rows in files.items():
        path.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")

    total = sum(len(v) for v in files.values())
    print(f"new={len(new_rows)} removed={removed} total={total}")
    from collections import Counter
    print("types", dict(Counter(r["type"] for v in files.values() for r in v)))
    print("scenes", dict(Counter(r["scene"] for v in files.values() for r in v)))
    print("files", {p.name: len(v) for p, v in sorted(files.items())})


if __name__ == "__main__":
    main()
