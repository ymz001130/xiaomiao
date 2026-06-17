"""
小喵技能宝典 — CATALOG 目录生成器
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

def read_skill_title(category, filename):
    """从 .md 文件读取技能标题"""
    path = os.path.join(SKILLS_DIR, category, filename)
    try:
        with open(path, "r", encoding="utf-8") as f:
            line = f.readline().strip()
            return line.lstrip("# ").strip()
    except:
        return filename.replace(".md", "")

def generate_catalog():
    lines = []
    lines.append("# 🐱 小喵技能全目录\n")
    lines.append("> 共 109 项技能，覆盖 18 个领域\n")
    lines.append("---\n")
    
    total = 0
    for cat in CATEGORY_ORDER:
        cat_path = os.path.join(SKILLS_DIR, cat)
        if not os.path.isdir(cat_path):
            continue
        
        files = sorted([f for f in os.listdir(cat_path) if f.endswith(".md")])
        if not files:
            continue
        
        display_name = CATEGORY_NAMES.get(cat, cat)
        lines.append(f"## {display_name} ({len(files)})\n")
        lines.append("| 技能名称 | 说明 |")
        lines.append("|----------|------|")
        
        for f in files:
            name = f.replace(".md", "")
            # Read the first line after the title to get description
            path = os.path.join(cat_path, f)
            with open(path, "r", encoding="utf-8") as fh:
                content = fh.read()
            desc = ""
            for line in content.split("\n"):
                if line.startswith("> **技能名称**"):
                    continue
                if line.strip() and not line.startswith("#") and not line.startswith(">"):
                    # Take first non-empty, non-heading, non-meta line
                    lines[-1] = lines[-1].rstrip()  # remove the separator
                    break
            
            # Get description from the file
            desc_lines = []
            in_desc = False
            for line in content.split("\n"):
                if line.strip() == "## 描述":
                    in_desc = True
                    continue
                if in_desc and line.strip() and not line.startswith("##"):
                    desc_lines.append(line.strip())
                    break
            
            desc = desc_lines[0] if desc_lines else ""
            lines.append(f"| [`{name}`](skills/{cat}/{f}) | {desc} |")
            total += 1
        
        lines.append("")
    
    lines.append("---\n")
    lines.append(f"**总计: {total} 项技能**\n")
    
    return "\n".join(lines)

if __name__ == "__main__":
    catalog = generate_catalog()
    outpath = "D:/xiaomiao/xiao-miao-skills/CATALOG.md"
    with open(outpath, "w", encoding="utf-8") as f:
        f.write(catalog)
    print(f"✅ CATALOG.md 生成成功！共扫描到 {catalog.count('| `[')} 项技能")
