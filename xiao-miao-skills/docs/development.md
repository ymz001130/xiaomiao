# 🛠️ 贡献指南

## 如何新增一个技能

1. 在对应分类目录下创建新的 `.md` 文件
2. 文件格式：

```markdown
# 技能名称

> **技能名称:** `skill-name`
> **分类:** `category-name`
> **标签:** `tag1` `tag2` `tag3`

## 描述

一句话说明这个技能的作用。

## 使用场景

列出这个技能的典型使用场景。

## 核心能力

描述这个技能包含的核心步骤和工作流。
```

3. 更新 `CATALOG.md` 添加新条目
4. 提交 PR

## 如何改进现有技能

- 发现描述不准确 → 修正
- 发现遗漏场景 → 补充
- 发现更好的方法 → 更新
- 技能过时 → 标注 `(deprecated)`

## 目录结构规范

```
skills/
  academic/         ← 学术类
  research/         ← 研究类 (最大分类)
  creative/         ← 创意设计
  software-development/ ← 软件开发
  workflow/         ← 工作流
  devops/           ← DevOps
  ...
```

## 代码规范

- Markdown 文件用 UTF-8 编码
- 文件名使用小写 kebab-case（`skill-name.md`）
- 每行不超过 80 字符（推荐）
- 中英文混排时，中英文之间加空格
