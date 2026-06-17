"""
小喵技能宝典 v2 — 自动生成全部 ~206 个技能文档
"""
import os

SKILLS_DIR = "D:/xiaomiao/xiao-miao-skills/skills"

# ── 全部 206 个技能（来自 skills_list） ──

OPENCLAW_SKILLS = [
    ("agent-browser", "Agent Browser 自动化", "面向 AI Agent 优化的无头浏览器自动化 CLI，支持无障碍树快照和基于 ref 的元素选择。"),
    ("agnes-ai-generation", "Agnes AI 内容生成", "调用 Agnes AI / Sapiens AI 的文本、图像和视频生成 API。支持文字、图片编辑、视频、动画帧等。"),
    ("ai-daily-news", "AI 日报", "按需生成 AI 医疗日报——检索最新 AI/医学新闻并推送摘要。"),
    ("api-gateway", "API 网关连接", "通过 Maton 管理的 API 路由连接外部服务。需要用户指定目标应用、账号和任务。"),
    ("auto-updater", "Hermes 自动更新", "每日基于 git 的 Hermes 自更新 cron。使用 no_agent=True 脚本模式——git fetch + pull，零 token 开销。"),
    ("automation-workflows", "自动化工作流设计", "设计和实现自动化工作流以节省时间并规模化运营。覆盖自动化机会识别、工作流设计、工具选择。"),
    ("browser-automation", "全能浏览器自动化", "整合 Stagehand CLI、Python Playwright、Browser Harness、Agent Browser、Playwright MCP 的浏览器自动化全能入口。"),
    ("browser-harness", "浏览器自愈测试", "整合 browser-screenshot + Playwright + 自愈机制的统一入口。"),
    ("browser-screenshot", "浏览器截图自动化", "基于 Python Playwright 的浏览器截图与轻量自动化。Windows 原生运行，不依赖 MCP。"),
    ("capability-evolver", "EvoMap 能力进化引擎", "AI Agent 自我进化引擎。分析运行时历史识别改进点，通过 EvoMap Hub 应用约束性进化。"),
    ("caveman", "野人压缩模式", "Agent 内部通信的 Token 压缩模式。削减约 75% 输出 token 同时保持事实准确。**仅限内部子代理链，禁止用户面对话**。"),
    ("daily-log", "日常日志维护", "维护每日活动日志和记忆文件，记录重要事件、决策和对话。"),
    ("desktop-control", "桌面自动化控制", "高级桌面自动化——鼠标、键盘和屏幕控制。"),
    ("document-release", "技术文档发布", "技术作家工具。更新项目文档。"),
    ("dream-kb-bridge", "梦境知识库桥接", "OpenClaw 梦境→Obsidian 知识库自动桥接。将 MEMORY.md 中的结构化记忆自动分类写入知识库 wiki。"),
    ("error", "错误处理参考", "错误类型、异常模式、HTTP 状态码、重试策略和可观测性参考。"),
    ("evolution-metrics-dashboard", "进化指标看板", "读取 evolver 状态文件生成 Markdown 性能指标看板，用于自省和早期停滞检测。"),
    ("evolver-performance-tracker", "Evolver 性能追踪", "实时追踪 evolver gene 成功率和停滞信号，写入性能指标以优化 gene 选择。"),
    ("exec-batch-helper", "批量执行助手", "提供通用的文件/JSON 操作（readJson/writeJson/readText/writeText/listDir 等）作为 Node.js API 调用。"),
    ("feishu-evolver-wrapper", "飞书 Evolver 包装器", "capability-evolver 的飞书集成包装器。管理进化循环生命周期，发送飞书卡片报告。"),
    ("gene-diversifier", "Gene 多样化器", "分析 evolver gene 使用模式并建议多样化的 gene 选择以突破停滞平台。"),
    ("github-cli", "GitHub CLI 综合参考", "覆盖 repos、issues、PRs、Actions、releases、gists、search、projects v2、API 等全面 gh 命令参考。"),
    ("graphify", "知识图谱构建器", "任意输入（代码、文档、论文、图片）→ 知识图谱 → 聚类社区 → HTML + JSON + 审计报告。"),
    ("gstack-skills", "GStack 开发工作流", "来自 YC CEO Garry Tan 的完整开发工作流套件。包含 /office-hours、/review、/ship 等命令。"),
    ("huashu-nuwa", "女娲造人技能", "输入人名/主题/模糊需求，自动深度调研→思维框架提炼→生成可运行的人物 Skill。"),
    ("humanizer", "文本人性化润色", "从文本中移除 AI 写作痕迹，使其听起来更自然。基于 Wikipedia 的 AI 写作特征检测指南。"),
    ("investigate", "系统化调查工具", "调试调查专家工具。系统化根因分析，帮助定位和解决复杂问题。"),
    ("longevity-literature", "抗衰老文献推送", "按需抗衰老研究文献推送。搜索 PubMed 和 web 获取最新长寿研究。"),
    ("memory-setup", "内存搜索设置", "启用和配置 Moltbot/Clawdbot 内存搜索以实现持久上下文。"),
    ("mermaid-diagrams", "Mermaid 图表", "使用 Mermaid 语法创建软件图表——类图、时序图、流程图、ERD、C4 架构图等。"),
    ("multi-search-engine", "多搜索引擎集成", "集成 16 个搜索引擎（7 中文 + 9 全球）。支持高级搜索运算符、时间过滤、站点搜索。"),
    ("obsidian", "Obsidian 笔记管理", "读取、搜索、创建和编辑 Obsidian 知识库中的笔记。"),
    ("openclaw-session-cleaner", "OpenClaw Session 清理", "清理 OpenClaw sessions、删除旧 cron session、压缩 session 文件。"),
    ("openclaw-weixin", "OpenClaw 微信集成", "OpenClaw 微信 channel 插件，支持扫码登录授权。接收微信消息、回复图文/文字/文件。"),
    ("ortho-literature", "脊柱外科文献推送", "按需脊柱外科/骨科文献推送。搜索 PubMed/Europe PMC 及中文来源。"),
    ("paper-blind-review-simulator", "双盲审稿模拟", "模拟严格的双盲评审专家，对论文进行系统多维学术评价。"),
    ("plan-ceo-review", "CEO 视角计划评审", "CEO/创始人视角的计划评审工具。重新思考问题、寻找 10 星级产品、挑战前提假设。"),
    ("plan-design-review", "设计师视角评审", "高级设计师视角的设计评审工具。检查用户体验、视觉设计一致性、交互流程。"),
    ("plan-eng-review", "工程经理评审", "工程经理视角的技术架构评审工具。锁定技术架构、评估实现方案。"),
    ("proactive-agent", "主动型 Agent", "将 AI Agent 从任务跟随者转变为主动伙伴，主动预判需求并持续改进。"),
    ("pubmed-literature", "PubMed 文献检索", "搜索 PubMed 医学文献，获取论文详情和全文内容。"),
    ("qa", "QA 测试与修复", "QA 负责人工具。系统化 QA 测试 Web 应用并修复发现的 bug。"),
    ("qa-only", "纯 QA 报告", "纯 QA 报告工具。只生成 bug 报告，不修复。"),
    ("repo-stats-collector", "仓库统计收集器", "分析仓库结构和复杂度，收集各类文件统计、代码行数、注释率等。"),
    ("retro", "团队回顾工具", "工程经理团队回顾工具。生成团队周报、迭代回顾。"),
    ("scrapling-mcp", "Scrapling 高级爬虫", "使用 Scrapling 进行高级网页爬取——MCP 原生指导提取、爬取和反反爬虫。"),
    ("scrapling-official", "Scrapling 官方爬虫", "使用 Scrapling 爬取网页，支持 Cloudflare Turnstile 绕过、隐形无头浏览、JS 渲染。"),
    ("self-improvement", "自我改进系统", "捕获学习、错误和修正以实现持续改进。"),
    ("ship", "发布工程工具", "完全自动化的代码发布工作流——检测、合并、测试、版本管理、更新日志、提交、推送。"),
    ("skill-manager", "技能管理器", "管理已安装技能生命周期——按上下文推荐、追踪安装、检查更新、清理未使用的。"),
    ("sn-image-base", "SenseNova 图片基底", "SenseNova-Skills 项目的基础层，提供底层图像生成、识别（VLM）和文本优化（LLM）API。"),
    ("sn-image-doctor", "SenseNova 环境诊断", "检查 sn-image-base 是否正确安装和配置，验证依赖和环境变量。"),
    ("sn-image-imitate", "SenseNova 风格模仿", "生成模仿参考图像风格的新图像，同时根据用户意图更新内容。"),
    ("sn-image-resume", "SenseNova 简历海报", "从对话中的简历内容生成设计的作品集简历图像。"),
    ("sn-infographic", "SenseNova 信息图", "生成具有多种布局类型和视觉风格的专业信息图。"),
    ("summarize", "URL/文件摘要", "使用 summarize CLI 对 URL 或文件进行摘要（web、PDF、图片、音频、YouTube）。"),
    ("task-monitor", "任务监控面板", "OpenClaw 会话和后台任务的实时 Web 仪表板，支持移动响应和自动刷新。"),
    ("todo-scanner", "TODO 扫描器", "扫描源文件中的 TODO/FIXME/HACK/NOTE 注释并生成结构化 Markdown 报告。"),
    ("video-transcript", "视频字幕提取", "从 B站/YouTube/通用 URL 提取字幕，生成中文学术摘要。"),
    ("web-rooter", "Web-Rooter CLI", "Web-Rooter CLI 认知框架与使用规范。覆盖诊断优先、分层检索、专用工具优先、认证管理。"),
    ("wechat-official-account", "微信公众号发布", "创建和发布微信公众号文章。支持 API（服务号）和浏览器自动化（个人订阅号）。"),
    ("screenshot", "截图工具", "捕获、检查和比较屏幕、窗口、区域、网页、模拟器和 CI 运行的截图。"),
    ("find", "渐进式搜索", "通过渐进式搜索扩展、多源验证和迭代优化找到任何内容。"),
    ("memory-setup", "内存搜索设置", "启用和配置持久内存搜索以保持上下文连续性。"),
    ("hermes-agent-openclaw", "OpenClaw 学习循环 Agent", "将 OpenClaw 转变为带工作区规则、技能提升、反射记忆和主动维护的学习循环 Agent。"),
    ("knowledge-base-openclaw", "OpenClaw 知识库", "个人知识库管理：将原材料持续消化为结构化 wiki。问答、图表和健康检查写回知识库。"),
    ("playwright-mcp", "Playwright 浏览器自动化", "通过 Playwright MCP 进行浏览器自动化。导航、点击、填表、截图、提取数据。"),
    ("word-docx", "Word 文档处理", "创建、检查和编辑 Microsoft Word 文档，支持样式、编号、修订、表格、节等。"),
    ("academic-author-skill", "医学论文翻译润色", "医学论文中译英 + 英文润色（基于达尔文进化机制）。"),
    ("academic-figure", "学术图表生成", "为医学文献摘要生成学术图表、示意图和视觉内容。"),
    ("academic-research", "学术论文检索", "使用 OpenAlex API（免费）搜索学术论文和进行文献综述。"),
    ("dot-skill", "Meta-Skill 引擎", "统一 meta-skill 引擎，把 colleague/relationship/celebrity 三类对象蒸馏成可复用 Skill。"),
    ("x-mastery-mentor", "X/Twitter 运营导师", "$10K/hr 级 X/Twitter 运营导师。基于顶级创作者方法论的完整选题-写作-增长操作手册。"),
    # 思维框架系列
    ("andrej-karpathy-perspective", "Karpathy 思维框架", "Andrej Karpathy 的思维框架与表达方式。基于20+篇博文、16段深度访谈的蒸馏。"),
    ("elon-musk-perspective", "马斯克思维框架", "马斯克的思维操作系统。基于传记、播客、推文、法庭证词、决策记录的深度调研。"),
    ("feynman-perspective", "费曼思维框架", "理查德·费曼的思维框架与表达方式。基于40+个一手来源的深度调研。"),
    ("ilya-sutskever-perspective", "Ilya 思维框架", "Ilya Sutskever 的思维框架与表达方式。基于12段一手对话、9篇学术论文等。"),
    ("mrbeast-perspective", "MrBeast 内容方法论", "MrBeast 的内容创造操作系统。基于泄露的内部培训手册、决策记录等。"),
    ("munger-perspective", "芒格思维框架", "查理·芒格的思维框架与表达方式。基于《穷查理宝典》、股东会演讲等50+来源。"),
    ("naval-perspective", "Naval 思维框架", "Naval Ravikant 的思维操作系统。基于著作、播客、推文等调研。"),
    ("paul-graham-perspective", "Paul Graham 思维框架", "Paul Graham 的思维框架与表达方式。基于200+篇 essays、12个播客/访谈。"),
    ("steve-jobs-perspective", "乔布斯思维框架", "史蒂夫·乔布斯的思维框架与表达方式。基于授权传记、演讲等30+一手来源。"),
    ("sun-yuchen-perspective", "孙宇晨思维框架", "孙宇晨的思维框架与行为逻辑。基于6个维度的深度调研。"),
    ("taleb-perspective", "塔勒布思维框架", "塔勒布的思维框架与表达方式。基于40+个来源的深度调研。"),
    ("trump-perspective", "特朗普思维框架", "唐纳德·特朗普的思维框架与行为逻辑。基于著作、长访谈等6个维度。"),
    ("zhang-yiming-perspective", "张一鸣思维框架", "张一鸣的思维框架与表达方式。基于6个维度的调研。"),
    ("zhangxuefeng-perspective", "张雪峰思维框架", "张雪峰的思维框架与表达方式。基于5本著作、15+篇采访的调研。"),
]

ADDITIONAL_SKILLS = {
    "autonomous-ai-agents": [
        ("claude-code", "Claude Code 子代理", "将编码任务委托给 Claude Code CLI（功能、PR）。"),
        ("hermes-agent", "Hermes Agent 配置", "配置、扩展或贡献 Hermes Agent。"),
        ("miao-nopua", "小喵 NoPUA 智慧包", "小喵的 NoPUA 智慧升级包——在遇到困难任务时提升认知高度。"),
        ("session-skill-extractor", "会话技能提取器", "从复杂 Agent 工作会话中自动提取可复用技能（SKILL.md）。"),
    ],
    "safety": [
        ("safety-lock", "安全护栏", "安全护栏 + 文件锁定 + 完全安全模式——整合 careful 的安全警告、freeze 的文件锁定和 guard 的组合模式。"),
    ],
    "security": [
        ("reverse-engineering", "全栈逆向工程", "全栈逆向工程技能包——二进制/APK/JS/固件/IDA/Frida/GDB/radare2/恶意软件分析/CTF。"),
    ],
    "smart-home": [
        ("openhue", "Philips Hue 智能灯控", "通过 OpenHue CLI 控制 Philips Hue 灯光、场景和房间。"),
    ],
    "red-teaming": [
        ("godmode", "LLM 红队测试", "Jailbreak LLM——Parseltongue、GODMODE、ULTRAPLINIAN。"),
    ],
    "automation": [
        ("iii-literature-pipeline", "脊柱外科文献流水线", "基于 iii 引擎的脊柱外科文献检索流水线（arXiv + PubMed + HTTP 网关）。"),
    ],
    "hermes-agent": [
        ("hermes-config-editing", "Hermes 配置编辑", "常见 config.yaml 坑和修复——Gateway 运行时覆盖、未知 key 导致 warning、patch 限制等。"),
    ],
}

def generate_skill_file(category, name, title, description):
    cat_dir = os.path.join(SKILLS_DIR, category)
    os.makedirs(cat_dir, exist_ok=True)
    
    tags_map = {
        "openclaw-imports": "openclaw automation tools",
        "autonomous-ai-agents": "autonomous agents delegation",
        "safety": "safety guardrail",
        "security": "security reverse-engineering",
        "smart-home": "smart-home iot",
        "red-teaming": "red-teaming security",
        "automation": "automation pipeline",
        "hermes-agent": "hermes config",
    }
    
    tags = tags_map.get(category, category)
    
    content = f"""# {title}

> **技能名称:** `{name}`
> **分类:** `{category}`
> **标签:** `{tags}`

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
    count = 0
    # 生成 openclaw-imports 分类
    for name, title, desc in OPENCLAW_SKILLS:
        generate_skill_file("openclaw-imports", name, title, desc)
        count += 1
    
    # 生成其他补充分类
    for category, skills in ADDITIONAL_SKILLS.items():
        for name, title, desc in skills:
            generate_skill_file(category, name, title, desc)
            count += 1
    
    return count

if __name__ == "__main__":
    total = generate_all()
    print(f"✅ 成功生成 {total} 个漏掉的技能文档（新分类）")
    
    # 统计现有各分类
    print("\n📊 全部技能统计：")
    cat_counts = {}
    for cat in sorted(os.listdir(SKILLS_DIR)):
        cat_path = os.path.join(SKILLS_DIR, cat)
        if os.path.isdir(cat_path):
            files = [f for f in os.listdir(cat_path) if f.endswith(".md")]
            if files:
                cat_counts[cat] = len(files)
                print(f"  {cat}: {len(files)}")
    print(f"\n  📊 总计: {sum(cat_counts.values())} 项技能，覆盖 {len(cat_counts)} 个领域")
