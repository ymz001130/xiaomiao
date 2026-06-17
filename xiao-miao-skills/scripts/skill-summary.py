"""
小喵技能宝典 — 技能统计工具

Usage:
    python skill-summary.py              # 详细统计
    python skill-summary.py --compact    # 简洁统计
"""
import os
import sys

SKILLS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "skills")

CATEGORY_ICONS = {
    "academic": "🔬", "research": "📚", "creative": "🎨",
    "software-development": "💻", "workflow": "🚀", "devops": "⚙️",
    "data-science": "📊", "pdf-processing": "📄", "media": "🎵",
    "github": "🌐", "productivity": "📋", "windows": "🪟",
    "email": "✉️", "mlops": "🤖", "web": "🌍",
    "troubleshooting": "🔧", "fallback-chain-repair": "🔄", "knowledge-base": "🧠",
    "openclaw-imports": "📦", "autonomous-ai-agents": "🤖",
    "safety": "🛡️", "security": "🔒", "smart-home": "🏠",
    "red-teaming": "⚔️", "automation": "🔧", "hermes-agent": "⚙️",
}

def collect_stats():
    stats = {}
    total = 0
    for cat in sorted(os.listdir(SKILLS_DIR)):
        cat_path = os.path.join(SKILLS_DIR, cat)
        if not os.path.isdir(cat_path):
            continue
        files = [f for f in os.listdir(cat_path) if f.endswith(".md")]
        if files:
            stats[cat] = len(files)
            total += len(files)
    return stats, total

def print_detail(stats, total):
    print("=" * 50)
    print("  🐱 小喵技能宝典 — 技能统计")
    print("=" * 50)
    print()
    for cat in sorted(stats.keys()):
        icon = CATEGORY_ICONS.get(cat, "📦")
        bar = "█" * min(stats[cat], 40)
        print(f"  {icon} {cat:30s} {stats[cat]:3d}  {bar}")
    print()
    print(f"  📊 总计: {total} 项技能，覆盖 {len(stats)} 个领域")
    print("=" * 50)

def print_compact(stats, total):
    parts = [f"{CATEGORY_ICONS.get(c,'📦')}{c}({n})" for c, n in sorted(stats.items())]
    print(f"🐱 {total} skills / {len(stats)} categories: {' · '.join(parts)}")

if __name__ == "__main__":
    stats, total = collect_stats()
    if "--compact" in sys.argv:
        print_compact(stats, total)
    else:
        print_detail(stats, total)
