"""
小喵技能宝典 — 自动生成所有技能文档
从技能数据库批量生成 skills/ 目录下的 .md 文件
"""
import os
import json

SKILLS_DIR = "D:/xiaomiao/xiao-miao-skills/skills"

# ── 所有技能数据（从 skills_list 采集） ──
SKILLS = {
    "academic": [
        ("academic-tweet-poster", "学术推文/海报设计", "基于 taste-skill 反模式设计体系改编，专为脊柱外科/医学学术内容定制的视觉设计规则，用于制作学术会议推文和海报。"),
        ("clinical-protocol-review", "临床研究方案审阅", "系统性审阅临床研究方案——覆盖内外部一致性、统计方法、伦理合规、可行性，按🔴🟡🟢三层优先级输出改进建议。"),
        ("manuscript-revision", "稿件修订与回复信", "按同行评审意见系统修订学术稿件 + 撰写审稿意见回复信，覆盖中英文，集成段落清晰度检查、声明-证据映射、评论分类与行动映射。"),
    ],
    "research": [
        ("arxiv", "arXiv 论文检索", "按关键词、作者、分类或 ID 搜索 arXiv 论文。"),
        ("blogwatcher", "博客/RSS 监控", "通过 blogwatcher-cli 工具监控博客和 RSS/Atom 订阅源。"),
        ("citation-manager", "引用管理与验证", "提取引用、验证引用存在性（DOI/PMID/arXiv）、交叉检查文中引用与参考文献列表一致性、格式合规检查（APA/AMA/Vancouver/IEEE）。"),
        ("clinical-decision-support", "临床决策支持", "生成专业临床决策支持文档，包括患者队列分析（生物标志物分层+结局）和治疗推荐报告（证据+决策算法），支持 GRADE 证据分级。"),
        ("clinical-flowchart", "临床流程图", "生成临床研究技术路线图——纯 HTML/SVG，匹配参考风格（细黑边框、无阴影、分支汇合、紧凑布局），用于伦理审查、研究方案、基金申请。"),
        ("clinical-reports", "临床报告撰写", "撰写病例报告（CARE 指南）、诊断报告、临床试验报告（ICH-E3）和患者文档（SOAP、H&P、出院小结）。"),
        ("crf-design", "CRF 病例观察表设计", "按临床研究方案制作结构化 CRF，覆盖筛查、基线、治疗、随访、不良事件等全部数据采集模块，输出 Word (.docx) 格式。"),
        ("docx", "Word 文档处理", "创建、读取、编辑、操作 Word 文档 (.docx)，支持目录、标题、页码、信头、图片插入、查找替换、审阅修订等。"),
        ("experimental-design", "实验设计", "设计实验和研究的结构化方法——选择设计、随机化、区组、处理组合，确保结果可解释。覆盖因子设计、响应面、交叉设计等。"),
        ("exploratory-data-analysis", "探索性数据分析", "对科学数据文件进行全面的探索性数据分析，自动检测文件类型，生成详细 Markdown 报告。支持 200+ 文件格式。"),
        ("infographics", "信息图生成", "使用 Nano Banana Pro AI 创建专业信息图，支持 10 种类型、8 种行业风格、色盲安全配色。"),
        ("last30days", "近30天社媒调研", "研究任何主题在过去30天内人们的真实讨论，从 Reddit、X、YouTube、TikTok、HN、GitHub 等平台采集。"),
        ("liteparse-prefilter", "LiteParse 文献预分拣", "用 LiteParse 快速扫描 PDF 后基于关键词打分三分类（🔥强相关/⚡中等/💤低），决定是否进入深度解析。"),
        ("literature-review", "系统文献综述", "使用多个学术数据库（PubMed、arXiv、bioRxiv、Semantic Scholar 等）或 Zotero 库进行系统文献综述和综合。"),
        ("markdown-mermaid-writing", "Markdown + Mermaid 写作", "综合 Markdown 和 Mermaid 图表写作技能，24种图表类型参考，9种文档模板，用于科学文档和报告。"),
        ("matplotlib", "Matplotlib 可视化", "低级绘图库提供精细控制，用于自定义图表、新颖绘图类型、科学工作流。输出 PNG/PDF/SVG。"),
        ("networkx", "NetworkX 网络分析", "创建、分析和可视化复杂网络与图结构，支持图算法（最短路径、中心性、聚类）、社区检测、网络生成。"),
        ("paper-lookup", "多数据库论文检索", "通过 REST API 搜索 10 个学术论文数据库：PubMed、PMC、bioRxiv、medRxiv、arXiv、OpenAlex、CrossRef、Semantic Scholar、CORE、Unpaywall。"),
        ("pdf", "PDF 综合处理", "PDF 文件的综合操作——读取/提取文本表格、合并/拆分、旋转页面、加水印、创建新 PDF、填写表单、OCR。"),
        ("peer-review", "同行评审", "结构化手稿/基金评审，带核查清单评估，覆盖方法论评估、统计有效性、报告标准（CONSORT/STROBE）和建设性反馈。"),
        ("pptx-template-engineering", "PPTX 模板逆向工程", "逆向工程 PowerPoint 模板——提取主题 DNA（颜色、字体）、幻灯片布局、形状/文本格式、媒体资产。"),
        ("pymc", "PyMC 贝叶斯建模", "使用 PyMC 进行贝叶斯建模——构建层次模型、MCMC（NUTS）、变分推断、LOO/WAIC 比较、后验检验。"),
        ("pyzotero", "Zotero 编程接口", "通过 pyzotero Python 客户端与 Zotero 库交互——增删改查条目、集合、标签、附件，构建研究自动化工作流。"),
        ("research-grants", "科研基金申请", "撰写竞争性研究计划，覆盖 NSF、NIH、DOE、DARPA 等机构，含机构特定格式、评审标准、预算编制。"),
        ("research-lookup", "研究信息检索", "使用 parallel-cli 搜索、Parallel Chat API 深度研究或 Perplexity sonar-pro-search 进行学术论文搜索。"),
        ("scholar-evaluation", "学者评估", "使用 ScholarEval 框架系统评估学术工作，覆盖问题提出、方法论、分析、写作等方面，提供定量评分和可操作反馈。"),
        ("scientific-writing", "科学写作", "核心深度研究与写作工具，采用 IMRAD 结构，支持引文（APA/AMA/Vancouver）、图表、报告指南（CONSORT/STROBE/PRISMA）。"),
        ("scikit-survival", "scikit-survival 生存分析", "基于 scikit-survival 的生存分析工具。"),
        ("seaborn", "Seaborn 统计可视化", "与 pandas 集成的统计可视化工具，用于快速探索分布、关系和分类比较。"),
        ("shap", "SHAP 模型可解释性", "使用 SHAP 进行机器学习模型解释——计算特征重要性，生成瀑布图、蜂群图、热力图等可解释性可视化。"),
        ("social-intelligence-monitor", "社媒情报监控", "设置多源社交媒体情报定期监控——扫描 Reddit、HN、GitHub、YouTube 等平台，编译结构化 DOCX 报告。"),
        ("statistical-analysis", "统计分析", "引导式统计分析，含检验选择、假设检验、功效分析、APA 格式报告。"),
        ("statistical-power", "统计功效与样本量", "样本量和统计功效计算，覆盖 t 检验、方差分析、比例检验、回归，以及基于模拟的设计（混合模型、整群随机等）。"),
        ("statsmodels", "Statsmodels 统计建模", "Python 统计模型库，适用于 OLS、GLM、混合模型、ARIMA 等详细诊断和推断。"),
        ("sympy", "SymPy 符号计算", "符号数学——代数、微积分、方程求解、符号线性代数、代码生成。"),
        ("treatment-plans", "治疗方案生成", "生成简洁（3-4页）、聚焦的医学治疗方案（LaTeX/PDF），覆盖所有临床专科，含 SMART 目标框架。"),
        ("xlsx", "Excel 电子表格", "创建、编辑、分析和转换 Excel 电子表格（.xlsx、.xlsm），支持公式、格式、财务模型、多工作表。"),
    ],
    "creative": [
        ("architecture-diagram", "SVG 架构图", "创建专业深色主题 SVG 图表——架构图、流程图、序列图、结构图、思维导图、时间线、状态机、数据流。8种语义色系。"),
        ("ascii-art", "ASCII 艺术", "pyfiglet、cowsay、boxes、图片转 ASCII 等艺术字工具。"),
        ("ascii-video", "ASCII 视频", "将视频/音频转换为彩色 ASCII MP4/GIF。"),
        ("baoyu-infographic", "宝鱼信息图", "21 种布局类型 × 22 种视觉风格的专业信息图生成器。"),
        ("claude-design", "HTML 设计原型", "一次性 HTML 设计原型——落地页、演示文稿、交互原型。"),
        ("comfyui", "ComfyUI 图像/视频生成", "安装、启动、管理 ComfyUI，使用节点工作流生成图像、视频和音频，支持参数注入。"),
        ("design-md", "DESIGN.md 规范", "编写/验证/导出 Google 风格 DESIGN.md token 规范文件。"),
        ("excalidraw", "Excalidraw 手绘图表", "手绘风格 Excalidraw JSON 图表（架构、流程、时序）。"),
        ("infographic-generator", "统一信息图生成器", "88 种布局 × 73 种视觉风格，自动选择后端（FAL/SenseNova/Nano Banana Pro）。"),
        ("manim-video", "Manim 动画视频", "Manim CE 动画——3Blue1Brown 风格的数学/算法演示视频。"),
        ("p5js", "p5.js 创意编程", "p5.js 草图——生成艺术、着色器、交互式、3D 可视化。"),
        ("popular-web-designs", "流行设计系统", "54 个真实设计系统（Stripe、Linear、Vercel 等）的 HTML/CSS 复现。"),
        ("pretext", "创意浏览器演示", "使用 @chenglou/pretext 构建创意浏览器演示——无 DOM 文本布局、ASCII 艺术、动力学排版。"),
        ("sketch", "HTML 快速原型", "一次性 HTML 线框图——2-3 个设计变体对比。"),
        ("writing-polisher", "文章润色大师", "融合 4 大开源技能精华，支持中英文，3 种模式，5 种音色，35 类 AI 痕迹分层输出。"),
    ],
    "software-development": [
        ("codegraph", "CodeGraph 代码知识图谱", "按需为代码项目构建语义知识图谱，加速 AI Agent 理解代码库，MCP 集成，全流程控制磁盘占用。"),
        ("hermes-agent-skill-authoring", "技能作者工具", "编写 in-repo SKILL.md——YAML 前置元数据、验证器、结构化模板。"),
        ("plan", "实施计划生成", "在实现前制定详细实施计划，咬碎任务（每个 2-5 分钟），包含完整代码、测试命令和验收标准。"),
        ("requesting-code-review", "代码审查请求", "在提交前进行自动化验证管线——静态安全扫描、基线回归检查、独立审查代理、自动修复循环。"),
        ("spike", "技术验证实验", "在正式构建前进行一次性实验以验证想法可行性。"),
        ("subagent-driven-development", "子代理驱动开发", "使用独立子代理执行实施计划，两阶段审查（规范合规→代码质量），每个任务全新隔离上下文。"),
        ("systematic-debugging", "系统化调试", "用于任何技术问题的结构化调试流程：测试失败、Bug、异常行为、构建错误。"),
        ("test-driven-development", "测试驱动开发", "添加新功能/修复 Bug/重构时的 TDD 流程——先写测试、验证失败、实现代码、验证通过。"),
        ("verification-before-completion", "完成前验证", "在声称任务完成、测试通过或 Bug 已修复前，运行验证命令并确认输出。"),
    ],
    "workflow": [
        ("feishu-doc-pipeline", "飞书文档管线", "通过自动化 cron 管线维护结构化的飞书 wiki 文档，覆盖文献追踪、会议纪要等周期性内容推送。"),
        ("multi-system-pipeline", "多系统同步管线", "设计和实施将数据同步到多个知识系统（KG、Obsidian、飞书 Wiki、PostgreSQL）的自动化管线。"),
        ("search-to-zotero-bridge", "文献检索→Zotero 桥接", "连接文献检索技能与 Zotero MCP，搜索到新文献后自动调用 API 入库、打标签、分集合、更新语义索引。"),
        ("zotero-literature-pipeline", "Zotero→Obsidian 精读管线", "从 Zotero MCP 获取文献原始语料，用中文精读模板生成结构化笔记，写入 Obsidian 知识库。"),
    ],
    "devops": [
        ("docker-service-deployment", "Docker 服务部署", "在 Windows 上部署基于 Docker 的基础设施服务——镜像拉取、容器生命周期、扩展验证、凭据管理。"),
        ("evomap-evolver", "EvoMap Evolver 管理", "EvoMap A2A 协议客户端 Evolver 的全生命周期管理——节点注册、Claim、钱包、A2A Hub 接入。"),
        ("mcp-server-install", "MCP Server 安装", "在 Windows 上安装和注册第三方 MCP Server——下载预编译二进制、添加到 config.yaml、JSON-RPC 握手验证。"),
        ("windows-api-key-management", "Windows API Key 管理", "在 Windows 上安全配置 API Key 到环境变量的完整工作流——避免 shell 截断/转义。"),
        ("windows-browser-setup", "Windows 浏览器配置", "注册自定义 Chromium 浏览器为默认浏览器 + Hermes CDP 连接 + Python 编程式 CDP 控制。"),
        ("windows-disk-analysis", "Windows 磁盘分析", "使用 Python os.scandir 和时间退避策略分析 C 盘大目录（Users、Windows、ProgramData）的空间使用。"),
        ("windows-disk-cleanup", "Windows 磁盘清理", "三级安全分类扫描→分析报告→用户确认→执行清理→验证结果，覆盖 15+ 类别。"),
    ],
    "data-science": [
        ("jupyter-live-kernel", "Jupyter 实时内核", "通过实时 Jupyter 内核（hamelnb）进行迭代式 Python 数据分析和探索。"),
        ("memory-management", "内存管理", "管理结构化内存的操作——Scope Recall 操作、内存分类与提升、清理临时记忆。"),
    ],
    "pdf-processing": [
        ("markitdown", "MarkItDown 文档转换", "Microsoft MarkItDown 工具——统一的多格式文档转 Markdown，支持 PDF/DOCX/PPTX/XLSX/EPUB/Audio/YouTube。"),
        ("opendataloader-pdf", "OpenDataLoader PDF", "将 PDF 转换为 AI-ready 的 Markdown/JSON/HTML 格式，为 AI 分析优化。"),
        ("pdf-to-docx", "PDF→DOCX 转换", "PDF 转 Word 文档格式转换，保留原始排版结构（表格、复选框、标题层级、字体样式），面向医学文档场景。"),
    ],
    "media": [
        ("gif-search", "GIF 搜索", "通过 Tenor API 搜索和下载 GIF（curl + jq）。"),
        ("songsee", "音频频谱分析", "音频频谱图和特征分析（mel、chroma、MFCC）。"),
        ("youtube-content", "YouTube 内容处理", "YouTube 转录文本→摘要、推文串、博客文章。"),
    ],
    "github": [
        ("codebase-inspection", "代码库检查", "使用 pygount 检查代码库——代码行数、语言分布、比例。"),
        ("github-auth", "GitHub 认证", "GitHub 认证设置——HTTPS Token、SSH 密钥、gh CLI 登录。"),
        ("github-code-review", "GitHub 代码审查", "审查 PR——差异对比、通过 gh/REST API 提交内联评论。"),
        ("github-issues", "GitHub Issues 管理", "创建、分类、标记、分配 GitHub Issues（gh 或 REST 方式）。"),
        ("github-pr-workflow", "GitHub PR 工作流", "GitHub PR 全生命周期——分支、提交、打开、CI、合并。"),
        ("github-repo-management", "GitHub 仓库管理", "克隆/创建/分叉仓库、管理远程仓库、Release 发布。"),
    ],
    "productivity": [
        ("airtable", "Airtable API", "通过 curl 调用 Airtable REST API——记录 CRUD、过滤器、批量更新。"),
        ("context-compression-continuity", "上下文压缩连续性", "在上下文压缩前后保持任务连续性——保存/恢复任务状态，从断点继续工作。"),
        ("google-workspace", "Google Workspace", "通过 gws CLI 或 Python 操作 Gmail、日历、云端硬盘、文档、表格。"),
        ("maps", "地图服务", "通过 OpenStreetMap/OSRM 进行地理编码、POI 搜索、路线规划、时区查询。"),
        ("nano-pdf", "Nano PDF 编辑", "通过 nano-pdf CLI（自然语言提示）编辑 PDF 文本/拼写错误/标题。"),
        ("notion", "Notion API", "通过 Notion API + ntn CLI 操作页面、数据库、Markdown、Workers。"),
        ("ocr-and-documents", "OCR 与文档解析", "从 PDF/扫描件（pymupdf、marker-pdf）和图片（PaddleOCR）提取文字。"),
        ("powerpoint", "PowerPoint 创建", "创建、读取、编辑 .pptx 演示文稿、幻灯片、笔记、模板。"),
        ("zotero-maintenance", "Zotero 插件管理", "Zotero 插件审计、分类、启用/禁用、清理维护工作流。"),
    ],
    "windows": [
        ("windows-system", "Windows 系统管理", "默认程序注册、注册表编辑、Chromium 浏览器配置、CDP 调试端口管理。"),
    ],
    "email": [
        ("himalaya", "Himalaya 邮件客户端", "通过 Himalaya CLI 进行终端 IMAP/SMTP 邮件操作。"),
    ],
    "mlops": [
        ("computer-vision-pipeline", "计算机视觉管线", "使用 supervision、ultralytics 等工具构建完整的计算机视觉处理管线。"),
        ("huggingface-hub", "HuggingFace Hub", "通过 hf CLI 搜索/下载/上传模型和数据集。"),
        ("local-model-deployment", "本地模型部署", "部署本地 GGUF 模型到 Ollama 并集成到 Hermes 配置中。"),
    ],
    "web": [
        ("agent-reach-integration", "Agent-Reach 集成", "安装和配置 Agent-Reach 通道，扩展 Hermes 的通信能力。"),
        ("amap-cli", "高德地图 CLI", "通过 CLI 操控 Electron 容器中的高德地图 JSAPI 2.0。"),
    ],
    "troubleshooting": [
        ("feishu-connection-troubleshooting", "飞书连接故障排查", "排查和修复飞书长连接断开的完整流程——WebSocket 断开症状识别、配置检查、代理环境影响诊断。"),
        ("nous-web-recovery", "Nous Web 恢复", "从 Nous 订阅/Firecrawl/辅助模块故障中恢复的流程。"),
    ],
    "fallback-chain-repair": [
        ("fallback-chain-repair", "Fallback 链修复", "Fallback 链健康诊断与修复完整工作流——检测、修复、验证 Hermes Agent 的 fallback 配置。"),
    ],
    "knowledge-base": [
        ("knowledge-base", "Obsidian 知识库", "长期知识库管理——Obsidian 知识库是喂给小喵的数据库。主人提问/写作时检索调用。"),
    ],
}

def generate_skill_file(category, name, title, description):
    """生成单个技能 .md 文件"""
    cat_dir = os.path.join(SKILLS_DIR, category)
    os.makedirs(cat_dir, exist_ok=True)
    
    # 构建标签
    tags = {
        "academic": "academic medical research",
        "research": "research academic literature",
        "creative": "creative design visualization",
        "software-development": "software-development coding dev",
        "workflow": "workflow automation pipeline",
        "devops": "devops infrastructure deployment",
        "data-science": "data-science analysis",
        "pdf-processing": "pdf document conversion",
        "media": "media audio video",
        "github": "github git version-control",
        "productivity": "productivity tools",
        "windows": "windows system",
        "email": "email communication",
        "mlops": "mlops model-deployment",
        "web": "web scraping automation",
        "troubleshooting": "troubleshooting debug",
        "fallback-chain-repair": "troubleshooting config",
        "knowledge-base": "knowledge management",
    }
    
    content = f"""# {title}

> **技能名称:** `{name}`
> **分类:** `{category}`
> **标签:** `{tags.get(category, name)}`

## 描述

{description}

## 使用场景

- 适用于 {category} 领域的专业任务
- 可通过 Hermes Agent 直接调用
- 与其他相关技能组合使用效果更佳

## 相关技能

在 `skills/{category}/` 目录下浏览同分类的其他技能。
"""
    
    filepath = os.path.join(cat_dir, f"{name}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    return filepath

def generate_all():
    """生成所有技能文件"""
    count = 0
    for category, skills in SKILLS.items():
        for name, title, desc in skills:
            path = generate_skill_file(category, name, title, desc)
            count += 1
    return count

if __name__ == "__main__":
    total = generate_all()
    print(f"✅ 成功生成 {total} 个技能文档")
    
    # 统计各分类
    print("\n📊 各分类统计：")
    for cat, skills in sorted(SKILLS.items()):
        print(f"  {cat}: {len(skills)}")
