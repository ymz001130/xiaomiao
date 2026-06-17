# 🐱 小喵技能宝典 · Miao Skills Collection

<div align="center">

**100+ AI 技能集合 · Hermes Agent 驱动的全能助手**

![License](https://img.shields.io/badge/license-MIT-blue)
![Skills](https://img.shields.io/badge/skills-205-blue)
![Category](https://img.shields.io/badge/categories-26-brightgreen)
![Status](https://img.shields.io/badge/status-active-success)

---

</div>

## 📖 这是什么？

**小喵技能宝典**是小喵（基于 Hermes Agent 的 AI 助手）拥有的全部技能集合。收藏涵盖 **205 项专业技能**，覆盖 26 个领域：

- 🔬 **学术研究** — 论文发表、临床方案审阅、系统综述
- 📚 **研究工具** — 文献检索、统计分析、贝叶斯建模、可视化
- 🎨 **创意设计** — 信息图、SVG 架构图、HTML 原型、手绘图表
- 💻 **软件开发** — TDD、代码审查、系统调试、架构设计
- 🚀 **工作流自动化** — 飞书管线、Zotero 管线、社媒监控
- ⚙️ **DevOps** — Docker 部署、MCP Server、Windows 管理
- 📊 **数据科学** — Jupyter 交互分析、内存管理
- 📄 **PDF 处理** — MarkItDown、OCR、DOCX 转换
- 🌐 **GitHub 工作流** — PR 审查、Issues、Release 管理
- 🎵 **多媒体** — YouTube 转录、音频特征分析
- 🪟 **Windows** — 注册表、浏览器 CDP、磁盘管理
- 🤖 **MLOps** — 模型部署、HuggingFace 集成
- 🔧 **故障排查** — 飞书连接、Nous 恢复

## 🗂️ 项目结构

```
xiao-miao-skills/
├── README.md              ← 你在这里
├── CATALOG.md             ← 全技能索引（推荐从这里开始）
├── QUICKSTART.md          ← 3 分钟快速上手
├── LICENSE
├── skills/                ← 技能本体（按领域分类）
│   ├── academic/        ─ 学术研究 (3)
│   ├── research/        ─ 研究工具 (37)
│   ├── creative/        ─ 创意设计 (15)
│   ├── software-development/  ─ 软件开发 (9)
│   ├── workflow/        ─ 工作流自动化 (4)
│   ├── devops/          ─ DevOps (7)
│   ├── productivity/    ─ 生产力工具 (9)
│   ├── data-science/    ─ 数据科学 (2)
│   ├── pdf-processing/  ─ PDF 处理 (3)
│   ├── media/           ─ 多媒体 (3)
│   ├── windows/         ─ Windows 系统 (1)
│   ├── github/          ─ GitHub 工作流 (6)
│   ├── mlops/           ─ MLOps (3)
│   ├── email/           ─ 邮件 (1)
│   ├── web/             ─ 网络工具 (2)
│   ├── troubleshooting/ ─ 故障排查 (2)
│   ├── fallback-chain-repair/  ─ Fallback 修复 (1)
│   ├── knowledge-base/  ─ 知识库 (1)
│   ├── openclaw-imports/  ─ OpenClaw 导入 (86)
│   ├── autonomous-ai-agents/  ─ 自主 AI Agent (4)
│   ├── safety/          ─ 安全护栏 (1)
│   ├── security/        ─ 安全工具 (1)
│   ├── smart-home/      ─ 智能家居 (1)
│   ├── red-teaming/     ─ 红队测试 (1)
│   ├── automation/      ─ 自动化工具 (1)
│   └── hermes-agent/    ─ Hermes 配置 (1)
├── docs/                  ─ 文档
│   ├── architecture.md
│   └── development.md
└── scripts/               ─ 辅助工具
    └── skill-summary.py
```

## 🚀 快速开始

```bash
git clone https://github.com/ymz001130/xiaomiao.git
cd xiaomiao/xiao-miao-skills
cat CATALOG.md
```

## 💡 快速导航

| 场景 | 技能 |
|------|------|
| 搜索最新论文 | [`arxiv`](skills/research/arxiv.md) |
| 写 SCI 论文 | [`scientific-writing`](skills/research/scientific-writing.md) |
| 审阅同行手稿 | [`peer-review`](skills/research/peer-review.md) |
| 创建架构图 | [`architecture-diagram`](skills/creative/architecture-diagram.md) |
| 配置 Docker | [`docker-service-deployment`](skills/devops/docker-service-deployment.md) |
| 飞书文档管理 | [`feishu-doc-pipeline`](skills/workflow/feishu-doc-pipeline.md) |
| 做统计分析 | [`statistical-analysis`](skills/research/statistical-analysis.md) |
| 审查 PR | [`github-code-review`](skills/github/github-code-review.md) |

## 🤝 贡献

详见 [`docs/development.md`](docs/development.md)。

## 📜 许可证

MIT

---

<div align="center"><b>小喵会一直陪着主人大人的喵～🐱💕</b></div>
