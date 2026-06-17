# 🚀 小喵技能宝典 — 3 分钟快速上手

## 1. 克隆仓库

```bash
git clone https://github.com/ymz001130/xiaomiao.git
cd xiaomiao/xiao-miao-skills
```

## 2. 浏览技能目录

从 [`CATALOG.md`](CATALOG.md) 开始，找到你感兴趣的分类：

```bash
cat CATALOG.md
```

## 3. 查看具体技能

```bash
# 查看文献检索技能
cat skills/research/literature-review.md

# 查看架构图技能
cat skills/creative/architecture-diagram.md
```

## 4. 快速查找

```bash
# 搜索你需要的技能
grep -ri "关键词" skills/
```

## 5. 技能统计

```bash
python scripts/skill-summary.py
```

---

**更多内容:** 查看 [`docs/architecture.md`](docs/architecture.md) 了解技能架构设计。
