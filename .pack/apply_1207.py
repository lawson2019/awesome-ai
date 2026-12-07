#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path.cwd()
DATA = ROOT / 'data'

NEW = {
 'models.json': [
  {
   'id': 'qwen3-5-9b',
   'name': 'Qwen3.5-9B',
   'zh': '9B 多模态小尺寸模型',
   'repo': 'Qwen/Qwen3.5-9B',
   'source': 'hf',
   'type': '模型',
   'sub': '多模态模型',
   'summary': 'Qwen3.5 系列的 9B 多模态模型：统一视觉-语言早期融合，原生 262K 上下文可扩到 1M，覆盖 201 种语言，官方称在推理、编码、Agent 与视觉理解基准上超过 Qwen3-VL。',
   'tags': ['9B', '多模态', '262K 上下文', '201 语言', 'Apache-2.0'],
   'host': 'yes',
   'doclang': '英文',
   'notes': '默认上下文是 262K，不是 1M；显存不够先降 context，但官方建议至少保留 128K 以维持 thinking 能力；SGLang 要装 main 分支，vLLM/Transformers 也要匹配 Qwen3.5 架构；生产高吞吐优先 SGLang/vLLM，不要用裸 Transformers 硬扛。 权重最后更新 2026-03，属于稳定发布而非停更，别只按最后修改时间判断模型新旧。',
   'alt': ['Qwen/Qwen3.8-27B', 'Qwen/Qwen4-35B-A3B'],
   'scene': '模型与部署',
  },
  {
   'id': 'kimi-k3-1-pro',
   'name': 'Kimi K3.1 Pro',
   'zh': '2.8T 级多模态 Agent 模型',
   'repo': 'moonshotai/Kimi-K3.1-Pro',
   'source': 'hf',
   'type': '模型',
   'sub': '多模态模型',
   'summary': 'Moonshot 的开放权重旗舰：2.8T 总参 / 104B 激活的 MoE，原生文本与图像输入，1M 上下文，MXFP4 权重 / MXFP8 激活的量化感知训练，面向编码、3D 创作、金融研究与 Agent 任务。',
   'tags': ['2.8T', 'MoE', '1M 上下文', '多模态', 'MXFP4'],
   'host': 'yes',
   'doclang': '英文',
   'notes': '2.8T 总参不是单机可跑，官方只给 vLLM/SGLang 多机 recipe，下载和部署要按集群规划；自定义 Kimi K3.1 Pro 许可，商用前逐条读；多轮工具调用要把 reasoning_content 和 tool_calls 原样回传，不能只回 content。',
   'alt': ['deepseek-ai/DeepSeek-V4.1-Flash', 'Qwen/Qwen4-35B-A3B'],
   'scene': '模型与部署',
  },
  {
   'id': 'pyannote-speaker-diarization-community-1',
   'name': 'pyannote Speaker Diarization Community-1',
   'zh': '社区版说话人分离管线',
   'repo': 'pyannote/speaker-diarization-community-1',
   'source': 'hf',
   'type': '模型',
   'sub': '语音识别',
   'summary': 'pyannote.audio 的社区版说话人分离管线，输入 16kHz 单声道音频，输出带起止时间的说话人分段；官方称在 AMI、DIHARD 3、CALLHOME 等基准上明显优于 3.1，并改进说话人计数与转写时间戳对齐。',
   'tags': ['说话人分离', '会议转写', '16kHz', 'CC-BY-4.0', 'gated'],
   'host': 'yes',
   'doclang': '英文',
   'notes': 'gated，需在 HF 接受用户条件并配 token；默认跑 CPU，转 GPU 要 pipeline.to(torch.device("cuda"))；立体声会自动混成单声道；社区版不是 pyannoteAI 的 precision-2，别把线上最高分当本地默认；离线部署要先把 pipeline 权重完整缓存。 社区版权重 2025-09 发布，但仍是 pyannote.audio 4.x 的推荐社区管线，不能按“最后更新”直接判死。',
   'alt': ['pyannote/speaker-diarization-3.1', 'OpenMOSS/MOSS-Transcribe-Diarize'],
   'scene': '工作与生活',
  },
 ],
 'media.json': [
  {
   'id': 'sam-3d-body-dinov3',
   'name': 'SAM 3D Body',
   'zh': '单图全身 3D 人体重建',
   'repo': 'facebook/sam-3d-body-dinov3',
   'source': 'hf',
   'type': '生成媒体',
   'sub': '3D 与数字人',
   'summary': 'Meta 的可提示单图全身 3D 人体网格重建模型：基于新的 MHR 参数化人体表示，同时估计身体、脚和手，支持 2D 关键点/掩码作为辅助提示，面向遮挡、极端姿态与复杂视角。',
   'tags': ['3D 人体', '单图重建', 'MHR', '可提示', 'gated'],
   'host': 'yes',
   'doclang': '英文',
   'notes': 'gated，要接受 SAM License 并登录 HF；推理要同时拿 model.ckpt 和 assets/mhr_model.pt，只下主权重跑不起来；输出在相机坐标系，接 Blender/Unity 前要做坐标转换；多人图会逐个检测，极端遮挡仍需复测。 权重 2025-12 发布，模型卡仍可访问；它是一次性发布的模型权重，不要用仓库提交频率衡量可用性。',
   'alt': ['facebook/sam3', 'microsoft/TRELLIS.2-4B'],
   'scene': '内容创作',
  },
  {
   'id': 'unlimited-svg',
   'name': 'Unlimited-SVG',
   'zh': '图像转可编辑 SVG',
   'repo': 'baidu/Unlimited-SVG',
   'source': 'hf',
   'type': '生成媒体',
   'sub': '图像生成',
   'summary': '百度推出的图像转 SVG 多模态模型：基于 DeepSeek-OCR 的 DeepEncoder 把 2048×2048 图像压到 1024 个视觉 token，MoE 每 token 仅激活约 0.5B 参数，可生成超过 1 万 token 的结构化 SVG。',
   'tags': ['图像转 SVG', '0.5B 激活', '长序列', 'DeepSeek-OCR', 'MIT'],
   'host': 'yes',
   'doclang': '英文',
   'notes': '固定 2048×2048 灰底画布，非方图会 pad；生成上限 30k token，复杂图可能截断，保存前要检查 </svg> 是否闭合；BF16 GPU + trust_remote_code，透明图先合白底，否则可能变黑；对 CAD/图表要把 temperature 压到 0–0.3。',
   'alt': ['QwenLM/Qwen-Image', 'deepseek-ai/DeepSeek-OCR'],
   'scene': '内容创作',
  },
  {
   'id': 'qwen-audio-agent',
   'name': 'Qwen Audio Agent',
   'zh': '实时语音 Agent 运行时',
   'repo': 'QwenAudio/qwen-audio-agent',
   'type': '生成媒体',
   'sub': '语音音频',
   'summary': 'Qwen 的实时语音 Agent 运行时：全双工对话、可打断，前端接 Qwen Audio、OpenAI、Gemini 等实时语音，后端通过 ACP/A2A 把耗时任务交给 Qwen Code、OpenCode、Claude Code 等 Agent，任务完成后结果自动回到对话。',
   'tags': ['实时语音', '全双工', 'ACP', '语音助手', '数字人'],
   'host': 'partial',
   'doclang': '双语',
   'notes': 'Node.js 22.22.2+ 或 24.15+；默认前端多是云语音（Bailian/OpenAI/Google/火山等 key），要全本地得另接 speech-to-speech 或 MiniCPM-o；后端 Codex/Claude Code 要装 ACP adapter；桌面端 macOS/Windows/Linux 能力不完全一致。',
   'alt': ['QwenLM/Qwen3-TTS', 'openai/whisper'],
   'scene': '工作与生活',
  },
 ],
 'infra.json': [
  {
   'id': 'basalt',
   'name': 'Basalt',
   'zh': 'Blackwell 本地推理引擎',
   'repo': 'jesdga95/basalt',
   'type': '推理与训练',
   'sub': '推理引擎',
   'summary': '面向 NVIDIA Blackwell 的本地 LLM 推理引擎：支持 Qwen3.8-Flash-Next、DeepSeek-V4.1-Flash、Qwen4-35B-A3B、Gemma 4、GLM-5.3-Flash 等模型，把 MoE 放不进显存的专家留在系统内存，并提供 OpenAI/Anthropic 兼容接口。',
   'tags': ['Blackwell', '本地推理', 'MoE', 'OpenAI 兼容', 'CUDA 13'],
   'host': 'yes',
   'doclang': '英文',
   'notes': '只支持 Blackwell sm_120（RTX 50 系、DGX Spark 等），CUDA 13；Linux 预编译包要 glibc 2.38，Ubuntu 22.04 要自己编或上容器；MoE 专家放内存，RAM 要按模型预留；模型需转成 Basalt 格式，不是通用 GGUF 加载器。',
   'alt': ['ollama/ollama', 'mudler/LocalAI'],
   'scene': '模型与部署',
  },
 ],
 'skills.json': [
  {
   'id': 'icm-architect',
   'name': 'ICM Architect',
   'zh': 'ICM 工作区设计 Skill',
   'repo': 'RinDig/icm-architect',
   'type': '工具与协议',
   'sub': 'Skill',
   'summary': '把流程、想法或问题设计成 ICM 工作区的 Agent Skill：用编号文件夹表达顺序、层级表达上下文边界、Markdown 文件保存状态，把多 Agent 编排换成单 Agent 按目录读取；也支持把现有仓库/笔记库重构为 ICM。',
   'tags': ['Agent Skills', 'ICM', '上下文工程', 'Markdown', '工作流'],
   'host': 'yes',
   'doclang': '英文',
   'notes': '是方法论+SKILL.md，不是运行时；文件夹必须叫 icm-architect，skill 名与目录一致；重构现有目录前会先给迁移图，但生产仓库仍要先备份；不读 SKILL.md 的客户端只能手动喂文件；它用 AGENTS.md 作入口，其他约定要加一行指针。',
   'alt': ['anthropics/skills', 'obra/superpowers'],
   'scene': '编程开发',
  },
 ],
 'agents.json': [
  {
   'id': 'agent-memory',
   'name': 'agent-memory',
   'zh': 'Markdown 长期记忆运行时',
   'repo': 'tigerless-labs/agent-memory',
   'type': 'Agent',
   'sub': '记忆',
   'summary': '给 Agent 用的长期记忆运行时：Markdown 文件是唯一真相，SQLite FTS5 索引可随时重建；按 L0 摘要→大纲→全文分层召回，写入在会话边界自动触发，睡眠期做整合与遗忘，不需要额外 API key。',
   'tags': ['长期记忆', 'Markdown', 'SQLite', 'Claude Code', 'Codex'],
   'host': 'yes',
   'doclang': '英文',
   'notes': '0.1.0，尚无 PyPI release，要从 checkout 安装，Python 3.12+；Codex 的 hook 有 trust prompt，Store 在 workspace 外要加 writable_roots；睡眠期删除只提案不自动执行；它依赖宿主 Agent 的 CLI 做判断，不是独立聊天模型。',
   'alt': ['mem0ai/mem0', 'MemTensor/MemOS'],
   'scene': '编程开发',
  },
  {
   'id': 'reef',
   'name': 'Reef',
   'zh': '自改进 Agent 训练基础设施',
   'repo': 'Human-Agent-Society/reef',
   'type': 'Agent',
   'sub': 'Agent Harness',
   'summary': '夹在 Agent 与模型之间的自改进基础设施：记录每次模型调用和反馈（测试结果、评分、用户评价），据此训练新权重或进化 Agent Harness（提示、规则、技能），并在 Agent 继续运行时切换服务版本。',
   'tags': ['自改进 Agent', 'Harness 优化', '反馈训练', 'SGLang', 'Apache-2.0'],
   'host': 'yes',
   'doclang': '英文',
   'notes': '训练权重需要 GPU 镜像（Slime/SGLang 或 Tinker），只有改 Harness 才能无 GPU 跑；PyPI 版本落后于 docs，recipes/examples 要用 checkout；它是研究/生产基础设施，不是开箱即用聊天壳；接现有 Agent 要改 OpenAI 兼容端点。',
   'alt': ['yc-software/qm', 'andrewyng/openworker'],
   'scene': '编程开发',
  },
 ],
}

existing_ids, existing_repos = set(), set()
for p in DATA.glob('*.json'):
    if p.name in {'meta.json', 'history.json'}:
        continue
    for e in json.loads(p.read_text(encoding='utf-8')):
        existing_ids.add(e.get('id'))
        existing_repos.add(e.get('repo'))

for fname, rows in NEW.items():
    p = DATA / fname
    data = json.loads(p.read_text(encoding='utf-8'))
    for e in rows:
        assert e['id'] not in existing_ids, e['id']
        assert e['repo'] not in existing_repos, e['repo']
        existing_ids.add(e['id']); existing_repos.add(e['repo'])
        data.append(e)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{fname}: {len(data)}')

readme = ROOT / 'README.md'
s = readme.read_text(encoding='utf-8')
readme.write_text(s.replace('1651', '1661').replace('1,651', '1,661'), encoding='utf-8')
about = ROOT / 'site/templates/about.html'
s = about.read_text(encoding='utf-8')
about.write_text(s.replace('1651', '1661').replace('1,651', '1,661'), encoding='utf-8')
changelog = ROOT / 'docs/CHANGELOG.md'
s = changelog.read_text(encoding='utf-8')
if '2026-12-07 · v0.17.0' not in s[:120]:
    entry = '''# 2026-12-07 · v0.17.0 · 每日收录（1651 → 1661）

- **新增 10 条**：GitHub 5 条、HF 开放权重 5 条。GitHub：Basalt（推理与训练 / 推理引擎）、ICM Architect（工具与协议 / Skill）、agent-memory（Agent / 记忆）、Reef（Agent / Agent Harness）、Qwen Audio Agent（生成媒体 / 语音音频）。HF：Qwen3.5-9B、Kimi K3.1 Pro（模型 / 多模态模型）、pyannote Speaker Diarization Community-1（模型 / 语音识别）、SAM 3D Body（生成媒体 / 3D 与数字人）、Unlimited-SVG（生成媒体 / 图像生成）。
- **补薄弱二级（归属口径）**：多模态模型 77 → 79、语音识别 36 → 37、3D 与数字人 30 → 31、图像生成 69 → 70、语音音频 71 → 72、推理引擎 27 → 28、Skill 91 → 92、记忆 12 → 13、Agent Harness 14 → 15。8 类型 / 43 二级 / 7 场景口径不变，没有新增、改名或迁移二级。
- **分类口径**：Qwen3.5-9B 与 Kimi K3.1 Pro 都是开放权重多模态基座，落「多模态模型」；pyannote 是说话人分离管线不是通用 ASR，落「语音识别」；SAM 3D Body 输出人体网格，落「3D 与数字人」；Unlimited-SVG 输出可编辑 SVG，落「图像生成」；Basalt 是运行层不是模型，落「推理引擎」；ICM Architect 是 SKILL.md 方法包，落「Skill」；agent-memory 只做记忆存储与检索，落「记忆」；Reef 是单 Agent 的自改进运行外壳，落「Agent Harness」；Qwen Audio Agent 是语音交互运行时，落「语音音频」。
- **许可与门槛提示**：Kimi K3.1 Pro 是自定义许可，pyannote Community-1 与 SAM 3D Body 是 gated（分别 CC-BY-4.0 / SAM License），Qwen3.5-9B 是 Apache-2.0，Unlimited-SVG 是 MIT；以上均写进 notes，商用或离线部署前需重新核对。
- **数据产物**：`data/meta.json` count 1651 → 1661、generated_at 2026-12-07；`README.md` 与 `site/templates/about.html` 的项目数口径同步为 1661；构建 `built 1661 entries -> dist/ (1678 files)`，`entries.json` / `entries-lite.json` 的 version 0.17.0、count 1661、generated_at 2026-12-07；10 个新增详情页均生成。
- **未收录**：`Ebony-Vinyl/dsh-our-free-model` 是免费额度插件模式，与收录口径不符；`asgeirtj/system_prompts_leaks`、`f/prompts.chat` 是提示词/资源合集，不是代码或模型；`the-daviddias/Front-End-Checklist`、`kunkundi/crossdesk` 与 AI 索引无关；`VoltAgent/awesome-design-md` 是纯清单；`anthropics/formal-math` 是 Lean 形式化研究工件，现有分类没有合适落点；`p-e-w/heretic` 已归档。
- **未恢复项**：增速榜与站内出站点击埋点仍为下线状态；`growth/submissions/` 原样保留。

'''
    changelog.write_text(entry + s, encoding='utf-8')
print('done')
