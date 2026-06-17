"""
小喵技能宝典 — CATALOG 目录生成器（v2，动态统计）
"""
import os

SKILLS_DIR = "D:/xiaomiao/xiao-miao-skills/skills"

CATEGORY_NAMES = {
    "academic": "🔬 学术研究",
    "research": "📚 研究工具",
    "creative": "🎨 创意设计",
    "software-development": "💻 软件开发",
    "workflow": "🚀 工作流自动化",
    "devops": "⚙️ DevOps",
    "data-science": "📊 数据科学",
    "pdf-processing": "📄 PDF 处理",
    "media": "🎵 多媒体",
    "github": "🌐 GitHub 工作流",
    "productivity": "📋 生产力工具",
    "windows": "🪟 Windows",
    "email": "✉️ 邮件",
    "mlops": "🤖 MLOps",
    "web": "🌍 网络工具",
    "troubleshooting": "🔧 故障排查",
    "fallback-chain-repair": "🔄 Fallback 修复",
    "knowledge-base": "🧠 知识库",
    "openclaw-imports": "📦 OpenClaw 导入技能",
    "autonomous-ai-agents": "🤖 自主 AI Agent",
    "safety": "🛡️ 安全护栏",
    "security": "🔒 安全工具",
    "smart-home": "🏠 智能家居",
    "red-teaming": "⚔️ 红队测试",
    "automation": "🔧 自动化工具",
    "hermes-agent": "⚙️ Hermes 配置",
}

CATEGORY_ORDER = [
    "academic", "research", "creative", "software-development",
    "workflow", "devops", "data-science", "pdf-processing",
    "media", "github", "productivity", "windows", "email",
    "mlops", "web", "troubleshooting", "fallback-chain-repair",
    "knowledge-base",
    "openclaw-imports",
    "autonomous-ai-agents",
    "safety", "security", "smart-home", "red-teaming",
    "automation", "hermes-agent",
]

def generate_catalog():
    lines = []
    total = 0
    cat_count = 0

    for cat in CATEGORY_ORDER:
        cat_path = os.path.join(SKILLS_DIR, cat)
        if not os.path.isdir(cat_path):
            continue

        files = sorted([f for f in os.listdir(cat_path) if f.endswith(".md")])
        if not files:
            continue

        cat_count += 1
        display_name = CATEGORY_NAMES.get(cat, cat)
        lines.append(f"## {display_name} ({len(files)})\n")
        lines.append("| 技能名称 | 说明 |")
        lines.append("|----------|------|")

        for f in files:
            name = f.replace(".md", "")
            path = os.path.join(cat_path, f)
            with open(path, "r", encoding="utf-8") as fh:
                content = fh.read()

            desc = ""
            in_desc = False
            for line in content.split("\n"):
                if line.strip() == "## 描述":
                    in_desc = True
                    continue
                if in_desc and line.strip() and not line.startswith("##"):
                    desc_lines_list = [line.strip()]
                    desc = desc_lines_list[0]
                    break

            lines.append(f"| [`{name}`](skills/{cat}/{f}) | {desc} |")
            total += 1

        lines.append("")

    # Now insert the title at the beginning (since total is known)
    title = f"# 🐱 小喵技能全目录\n\n> 共 {total} 项技能，覆盖 {cat_count} 个领域\n\n---\n"
    lines.insert(0, title)

    return "\n".join(lines)

if __name__ == "__main__":
    catalog = generate_catalog()
    outpath = "D:/xiaomiao/xiao-miao-skills/CATALOG.md"
    with open(outpath, "w", encoding="utf-8") as f:
        f.write(catalog)
    print(f"✅ CATALOG.md 生成成功！共扫描到 {catalog.count('| `[')} 项技能")
